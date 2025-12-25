"""
ItemCF (基于物品的协同过滤) 算法实现

核心思想：如果用户喜欢物品A，那么推荐与A相似的物品B
相似度计算：基于共同喜欢两个物品的用户数量

步骤：
1. 构建用户-物品交互矩阵
2. 计算物品之间的相似度
3. 为用户推荐与其历史喜欢物品相似的物品
"""

import numpy as np
import pandas as pd
from collections import defaultdict
from typing import Dict, List, Tuple, Set



class ItemCF:
    """基于物品的协同过滤推荐器"""
    
    def __init__(self, similarity_top_k: int = 20):
        """
        Args:
            similarity_top_k: 每个物品保留相似度最高的K个物品
        """
        self.similarity_top_k = similarity_top_k
        self.item_similarity: Dict[str, List[Tuple[str, float]]] = {}  # 物品相似度矩阵
        self.user_items: Dict[str, Set[str]] = {}  # 用户交互过的物品
        self.item_users: Dict[str, Set[str]] = {}  # 物品被哪些用户交互过
        
    def fit(self, interactions: pd.DataFrame):
        """
        训练模型 - 计算物品相似度
        
        Args:
            interactions: 用户行为数据，需要包含 user_id, item_id 列
        """
        print("=" * 50)
        print("开始训练 ItemCF 模型")
        print("=" * 50)
        
        # Step 1: 构建倒排索引
        print("\n[Step 1] 构建用户-物品倒排索引...")
        self._build_index(interactions)
        print(f"  - 用户数量: {len(self.user_items)}")
        print(f"  - 物品数量: {len(self.item_users)}")
        
        # Step 2: 计算物品相似度
        print("\n[Step 2] 计算物品相似度...")
        self._compute_item_similarity()
        print(f"  - 相似度矩阵构建完成，每个物品保留Top-{self.similarity_top_k}相似物品")
        
        print("\n✅ 模型训练完成!")
        
    def _build_index(self, interactions: pd.DataFrame):
        """构建用户-物品和物品-用户的倒排索引"""
        self.user_items = defaultdict(set)
        self.item_users = defaultdict(set)
        
        for _, row in interactions.iterrows():
            user_id = str(row['user_id'])
            item_id = str(row['item_id'])
            self.user_items[user_id].add(item_id)
            self.item_users[item_id].add(user_id)
            
    def _compute_item_similarity(self):
        """
        计算物品相似度
        
        使用余弦相似度的简化版本：
        sim(i, j) = |U(i) ∩ U(j)| / sqrt(|U(i)| * |U(j)|)
        
        其中 U(i) 是喜欢物品i的用户集合
        """
        # 统计物品共现次数
        item_pair_count = defaultdict(int)  # (item_i, item_j) -> 共现次数
        item_count = defaultdict(int)  # item -> 被交互次数
        
        # 遍历每个用户，统计其交互物品的两两共现
        for user_id, items in self.user_items.items():
            items_list = list(items)
            for i, item_i in enumerate(items_list):
                item_count[item_i] += 1
                for j in range(i + 1, len(items_list)):
                    item_j = items_list[j]
                    # 无向，两个方向都记录
                    item_pair_count[(item_i, item_j)] += 1
                    item_pair_count[(item_j, item_i)] += 1
                    
        # 计算相似度
        item_sim_dict = defaultdict(list)
        
        for (item_i, item_j), co_count in item_pair_count.items():
            # 余弦相似度
            similarity = co_count / np.sqrt(item_count[item_i] * item_count[item_j])
            item_sim_dict[item_i].append((item_j, similarity))
            
        # 每个物品只保留Top-K相似的物品
        self.item_similarity = {}
        for item_id, sim_list in item_sim_dict.items():
            # 按相似度降序排列，取Top-K
            sorted_sim = sorted(sim_list, key=lambda x: -x[1])[:self.similarity_top_k]
            self.item_similarity[item_id] = sorted_sim
            
    def recommend(self, user_id: str, top_n: int = 10) -> List[Tuple[str, float]]:
        """
        为用户生成推荐
        
        Args:
            user_id: 用户ID
            top_n: 推荐物品数量
            
        Returns:
            [(item_id, score), ...] 推荐列表
        """
        user_id = str(user_id)
        
        if user_id not in self.user_items:
            print(f"⚠️ 用户 {user_id} 不在训练数据中，无法推荐")
            return []
            
        # 用户已交互过的物品（需要排除）
        user_history = self.user_items[user_id]
        
        # 候选物品得分
        candidate_scores = defaultdict(float)
        
        # 遍历用户历史交互的物品
        for hist_item in user_history:
            if hist_item not in self.item_similarity:
                continue
                
            # 获取与该物品相似的物品
            for similar_item, similarity in self.item_similarity[hist_item]:
                # 排除用户已经交互过的物品
                if similar_item not in user_history:
                    candidate_scores[similar_item] += similarity
                    
        # 按得分排序，取Top-N
        sorted_candidates = sorted(candidate_scores.items(), key=lambda x: -x[1])[:top_n]
        
        return sorted_candidates
    
    def explain_recommendation(self, user_id: str, recommended_item: str) -> List[Tuple[str, float]]:
        """
        解释为什么推荐某个物品
        
        Args:
            user_id: 用户ID
            recommended_item: 被推荐的物品ID
            
        Returns:
            [(历史物品, 相似度), ...] 导致该推荐的原因
        """
        user_id = str(user_id)
        recommended_item = str(recommended_item)
        
        if user_id not in self.user_items:
            return []
            
        user_history = self.user_items[user_id]
        reasons = []
        
        for hist_item in user_history:
            if hist_item in self.item_similarity:
                for sim_item, similarity in self.item_similarity[hist_item]:
                    if sim_item == recommended_item:
                        reasons.append((hist_item, similarity))
                        break
                        
        return sorted(reasons, key=lambda x: -x[1])


def generate_sample_data() -> pd.DataFrame:
    """
    生成模拟的用户行为数据
    
    模拟场景：电商平台的用户购买记录
    """
    # 模拟数据：用户购买商品的记录
    data = {
        'user_id': [
            'u001', 'u001', 'u001', 'u001',  # 用户1买了4个商品
            'u002', 'u002', 'u002',           # 用户2买了3个商品
            'u003', 'u003', 'u003', 'u003',   # 用户3买了4个商品
            'u004', 'u004', 'u004',           # 用户4
            'u005', 'u005', 'u005', 'u005',   # 用户5
            'u006', 'u006',                   # 用户6
            'u007', 'u007', 'u007',           # 用户7
            'u008', 'u008', 'u008', 'u008',   # 用户8
        ],
        'item_id': [
            'iPhone', 'AirPods', 'MacBook', 'iPad',      # 用户1: 苹果全家桶
            'iPhone', 'AirPods', 'AppleWatch',           # 用户2: 苹果用户
            'MacBook', 'iPad', 'AirPods', 'iPhone',      # 用户3: 苹果用户
            '小米手机', '小米耳机', '小米手环',            # 用户4: 小米用户
            '华为手机', '华为耳机', '华为手表', '华为平板', # 用户5: 华为用户
            'iPhone', 'MacBook',                         # 用户6: 苹果用户
            '小米手机', '小米耳机', '小米平板',            # 用户7: 小米用户
            '华为手机', '华为耳机', '华为平板', '华为手表', # 用户8: 华为用户
        ]
    }
    
    return pd.DataFrame(data)


def main():
    """主函数：演示ItemCF的使用"""
    
    print("\n" + "=" * 60)
    print("🎯 ItemCF 协同过滤推荐算法演示")
    print("=" * 60)
    
    # 1. 生成模拟数据
    print("\n📊 [数据准备] 生成模拟用户行为数据...")
    interactions = generate_sample_data()
    print(f"\n用户行为数据预览:")
    print(interactions.to_string(index=False))
    
    # 2. 训练模型
    print("\n")
    model = ItemCF(similarity_top_k=10)
    model.fit(interactions)
    
    # 3. 查看物品相似度
    print("\n" + "=" * 50)
    print("📈 物品相似度 Top-3")
    print("=" * 50)
    for item, sim_list in list(model.item_similarity.items())[:5]:
        print(f"\n【{item}】的相似物品:")
        for sim_item, score in sim_list[:3]:
            print(f"  → {sim_item}: {score:.4f}")
    
    # 4. 生成推荐
    print("\n" + "=" * 50)
    print("🎁 为用户生成推荐")
    print("=" * 50)
    
    # 假设有个新用户，只买了iPhone
    test_user = 'u006'  # 这个用户买了 iPhone 和 MacBook
    print(f"\n用户 {test_user} 的历史购买: {model.user_items[test_user]}")
    
    recommendations = model.recommend(test_user, top_n=5)
    print(f"\n为用户 {test_user} 推荐的商品:")
    for i, (item_id, score) in enumerate(recommendations, 1):
        print(f"  {i}. {item_id} (得分: {score:.4f})")
        
        # 解释推荐原因
        reasons = model.explain_recommendation(test_user, item_id)
        for hist_item, sim in reasons:
            print(f"     ↳ 因为你买过 [{hist_item}], 相似度={sim:.4f}")
    
    # 5. 测试冷启动用户
    print("\n" + "=" * 50)
    print("❄️ 冷启动测试")
    print("=" * 50)
    cold_user = 'new_user_999'
    print(f"\n尝试为新用户 {cold_user} 推荐...")
    model.recommend(cold_user, top_n=5)
    
    print("\n" + "=" * 60)
    print("✅ 演示完成!")
    print("=" * 60)


if __name__ == '__main__':
    main()
