# 推荐系统开发学习路线

> 📅 创建时间：2025-12-25
> 🎯 目标：从Java开发转型Python推荐系统开发

---

## 📋 学习路线概览

```mermaid
graph TD
    A[阶段1: Python基础] --> B[阶段2: 数据科学基础]
    B --> C[阶段3: 机器学习入门]
    C --> D[阶段4: 推荐系统专项]
    D --> E[阶段5: 深度学习推荐]
    E --> F[阶段6: 工程化实践]
```

| 阶段 | 主题 | 预计时间 | 难度 |
|------|------|----------|------|
| 1 | Python基础 | 2-3周 | ⭐ |
| 2 | 数据科学基础 | 3-4周 | ⭐⭐ |
| 3 | 机器学习入门 | 4-6周 | ⭐⭐⭐ |
| 4 | 推荐系统专项 | 4-6周 | ⭐⭐⭐ |
| 5 | 深度学习推荐 | 4-6周 | ⭐⭐⭐⭐ |
| 6 | 工程化实践 | 持续 | ⭐⭐⭐⭐ |

---

## 🐍 阶段1: Python基础 (2-3周)

> [!TIP]
> 作为Java开发者，你已经有了编程基础，Python的学习会相对快速。重点关注Python的独特特性。

### 1.1 Python语言核心

#### 学习内容
- [ ] Python基础语法（与Java的对比学习）
- [ ] 数据类型：list、tuple、dict、set
- [ ] 列表推导式、生成器
- [ ] 函数式编程：lambda、map、filter、reduce
- [ ] 面向对象编程（与Java对比）
- [ ] 装饰器和上下文管理器
- [ ] 异常处理
- [ ] 模块和包管理

#### 推荐资源
| 资源类型 | 名称 | 链接/说明 |
|----------|------|-----------|
| 📚 书籍 | 《Python编程：从入门到实践》 | 适合入门 |
| 📚 书籍 | 《流畅的Python》 | 进阶必读 |
| 🎥 视频 | 廖雪峰Python教程 | https://www.liaoxuefeng.com/wiki/1016959663602400 |
| 💻 实践 | LeetCode Python练习 | 用Python刷之前Java刷过的题 |

#### Java vs Python 快速对照

```python
# Java: ArrayList<String> list = new ArrayList<>();
# Python:
list = []

# Java: Map<String, Integer> map = new HashMap<>();
# Python:
dict = {}

# Java: for (int i = 0; i < 10; i++)
# Python:
for i in range(10):
    pass

# Java: list.stream().filter(x -> x > 0).collect(Collectors.toList())
# Python:
[x for x in list if x > 0]
```

### 1.2 Python开发环境

- [ ] Anaconda/Miniconda 环境管理
- [ ] Jupyter Notebook 使用
- [ ] VS Code / PyCharm 配置
- [ ] pip/conda 包管理
- [ ] 虚拟环境 (venv/conda env)

---

## 📊 阶段2: 数据科学基础 (3-4周)

> [!IMPORTANT]
> 这个阶段是机器学习的基础，务必打牢！

### 2.1 数学基础

#### 线性代数 (1周)
- [ ] 向量和矩阵运算
- [ ] 矩阵乘法和转置
- [ ] 特征值和特征向量
- [ ] 矩阵分解（SVD、PCA基础）

**推荐资源：**
- 📚 《线性代数应该这样学》
- 🎥 3Blue1Brown 线性代数本质 (B站有中文字幕)
- 💻 MIT 18.06 线性代数公开课

#### 概率统计 (1周)
- [ ] 概率分布（正态分布、伯努利分布等）
- [ ] 条件概率和贝叶斯定理
- [ ] 期望、方差、协方差
- [ ] 假设检验基础

**推荐资源：**
- 📚 《统计学习方法》第一章
- 🎥 可汗学院统计学

#### 微积分基础 (选修)
- [ ] 导数和偏导数
- [ ] 梯度和梯度下降
- [ ] 链式法则

### 2.2 NumPy

- [ ] ndarray 基础操作
- [ ] 数组索引和切片
- [ ] 广播机制
- [ ] 矩阵运算
- [ ] 随机数生成

```python
import numpy as np

# 基础操作示例
arr = np.array([1, 2, 3, 4, 5])
matrix = np.random.randn(3, 4)  # 3x4随机矩阵
dot_product = np.dot(matrix, matrix.T)  # 矩阵乘法
```

### 2.3 Pandas

- [ ] Series 和 DataFrame
- [ ] 数据读取和存储 (CSV, JSON, SQL)
- [ ] 数据清洗和预处理
- [ ] 数据筛选和过滤
- [ ] 分组聚合操作
- [ ] 数据合并 (merge, join, concat)
- [ ] 时间序列处理

```python
import pandas as pd

# 推荐系统中常用操作
df = pd.read_csv('user_behavior.csv')
user_stats = df.groupby('user_id').agg({
    'click': 'sum',
    'purchase': 'sum',
    'view_time': 'mean'
})
```

### 2.4 数据可视化

- [ ] Matplotlib 基础绑图
- [ ] Seaborn 统计图表
- [ ] Plotly 交互式可视化 (可选)

**推荐资源：**
- 📚 《利用Python进行数据分析》(Wes McKinney)
- 💻 Kaggle Learn 免费课程

---

## 🤖 阶段3: 机器学习入门 (4-6周)

### 3.1 机器学习概念

- [ ] 监督学习 vs 无监督学习 vs 强化学习
- [ ] 训练集、验证集、测试集
- [ ] 过拟合和欠拟合
- [ ] 交叉验证
- [ ] 偏差-方差权衡
- [ ] 评估指标 (准确率、精确率、召回率、F1、AUC)

### 3.2 经典算法

#### 监督学习
| 算法 | 应用场景 | 优先级 |
|------|----------|--------|
| 线性回归 | 预测连续值 | ⭐⭐⭐ |
| 逻辑回归 | 二分类问题 | ⭐⭐⭐⭐⭐ |
| 决策树 | 分类/回归 | ⭐⭐⭐⭐ |
| 随机森林 | 集成学习 | ⭐⭐⭐⭐ |
| GBDT/XGBoost/LightGBM | 排序/CTR预估 | ⭐⭐⭐⭐⭐ |
| SVM | 分类问题 | ⭐⭐⭐ |

#### 无监督学习
| 算法 | 应用场景 | 优先级 |
|------|----------|--------|
| K-Means | 用户聚类 | ⭐⭐⭐⭐ |
| 层次聚类 | 商品分类 | ⭐⭐⭐ |
| PCA | 降维 | ⭐⭐⭐ |

### 3.3 Scikit-learn 实践

```python
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# 典型工作流
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print(classification_report(y_test, predictions))
```

### 3.4 特征工程

> [!IMPORTANT]
> 特征工程是决定模型效果的关键因素，在推荐系统中尤为重要！

- [ ] 数值特征处理（标准化、归一化）
- [ ] 类别特征编码（One-Hot、Label Encoding）
- [ ] 特征交叉
- [ ] 缺失值处理
- [ ] 特征选择

**推荐资源：**
- 📚 《机器学习》(周志华 西瓜书)
- 📚 《统计学习方法》(李航)
- 🎥 吴恩达机器学习课程 (Coursera)
- 💻 Kaggle入门竞赛实践

---

## 🎯 阶段4: 推荐系统专项 (4-6周)

> [!NOTE]
> 这是你工作的核心领域，需要重点学习！

### 4.1 推荐系统概述

- [ ] 推荐系统的发展历史
- [ ] 推荐系统架构：召回 -> 粗排 -> 精排 -> 重排
- [ ] 冷启动问题
- [ ] 推荐系统评估指标

```mermaid
graph LR
    A[全量物品池] --> B[召回]
    B --> |千级候选| C[粗排]
    C --> |百级候选| D[精排]
    D --> |十级候选| E[重排]
    E --> F[最终展示]
```

### 4.2 协同过滤

#### 基于用户的协同过滤 (User-CF)
- [ ] 用户相似度计算
- [ ] K近邻推荐

#### 基于物品的协同过滤 (Item-CF)
- [ ] 物品相似度计算
- [ ] 相似物品推荐

```python
# Item-CF 简单示例
from collections import defaultdict
import numpy as np

def item_cf_recommend(user_id, user_item_matrix, item_similarity, top_k=10):
    """基于物品的协同过滤推荐"""
    user_items = set(user_item_matrix[user_id].keys())
    scores = defaultdict(float)
    
    for item in user_items:
        for similar_item, similarity in item_similarity[item][:50]:
            if similar_item not in user_items:
                scores[similar_item] += similarity
    
    return sorted(scores.items(), key=lambda x: -x[1])[:top_k]
```

#### 矩阵分解
- [ ] SVD 分解
- [ ] ALS 算法
- [ ] 隐语义模型 (LFM)

### 4.3 基于内容的推荐

- [ ] 用户画像构建
- [ ] 物品特征提取
- [ ] TF-IDF
- [ ] 内容相似度计算

### 4.4 推荐系统评估

| 指标类型 | 指标名称 | 说明 |
|----------|----------|------|
| 准确率 | Precision@K | 推荐列表中相关物品的比例 |
| 召回率 | Recall@K | 相关物品被推荐的比例 |
| 排序 | NDCG@K | 考虑位置的排序质量 |
| 排序 | MRR | 第一个相关物品的位置 |
| 多样性 | Coverage | 物品覆盖率 |
| 新颖性 | Novelty | 推荐长尾物品的能力 |

**推荐资源：**
- 📚 《推荐系统实践》(项亮) - 入门必读
- 📚 《深度学习推荐系统》(王喆) - 进阶必读
- 🎥 推荐系统系列课程 (YouTube/B站)
- 💻 MovieLens 数据集实践

---

## 🧠 阶段5: 深度学习推荐 (4-6周)

### 5.1 深度学习基础

- [ ] 神经网络基础
- [ ] 反向传播算法
- [ ] 激活函数
- [ ] 优化器 (SGD, Adam)
- [ ] 正则化技术 (Dropout, BatchNorm)

### 5.2 深度学习框架

选择一个主攻（推荐 PyTorch）：

| 框架 | 特点 | 推荐度 |
|------|------|--------|
| PyTorch | 动态图，易调试，学术界主流 | ⭐⭐⭐⭐⭐ |
| TensorFlow | 工业部署成熟 | ⭐⭐⭐⭐ |

```python
import torch
import torch.nn as nn

# 简单推荐模型示例
class SimpleRecommender(nn.Module):
    def __init__(self, n_users, n_items, embedding_dim):
        super().__init__()
        self.user_embedding = nn.Embedding(n_users, embedding_dim)
        self.item_embedding = nn.Embedding(n_items, embedding_dim)
    
    def forward(self, user_ids, item_ids):
        user_emb = self.user_embedding(user_ids)
        item_emb = self.item_embedding(item_ids)
        return (user_emb * item_emb).sum(dim=1)
```

### 5.3 推荐系统深度学习模型

#### 召回模型
| 模型 | 年份 | 特点 | 优先级 |
|------|------|------|--------|
| YouTube DNN | 2016 | 双塔结构开创者 | ⭐⭐⭐⭐⭐ |
| DSSM | 2013 | 语义匹配 | ⭐⭐⭐⭐ |
| Item2Vec | 2016 | 物品向量化 | ⭐⭐⭐⭐ |

#### 排序模型
| 模型 | 年份 | 特点 | 优先级 |
|------|------|------|--------|
| Wide & Deep | 2016 | 记忆+泛化 | ⭐⭐⭐⭐⭐ |
| DeepFM | 2017 | FM + DNN | ⭐⭐⭐⭐⭐ |
| DCN | 2017 | 交叉网络 | ⭐⭐⭐⭐ |
| DIN | 2018 | 注意力机制 | ⭐⭐⭐⭐⭐ |
| DIEN | 2019 | 序列建模 | ⭐⭐⭐⭐ |

#### 序列推荐
| 模型 | 特点 | 优先级 |
|------|------|--------|
| GRU4Rec | RNN序列建模 | ⭐⭐⭐⭐ |
| SASRec | Self-Attention | ⭐⭐⭐⭐⭐ |
| BERT4Rec | 双向Transformer | ⭐⭐⭐⭐ |

### 5.4 Embedding技术

- [ ] Word2Vec 原理
- [ ] Item2Vec
- [ ] Graph Embedding (DeepWalk, Node2Vec)
- [ ] 预训练模型应用

**推荐资源：**
- 📚 《深度学习推荐系统》(王喆)
- 🎥 李宏毅深度学习课程
- 📄 经典论文阅读
- 💻 复现经典模型

---

## 🛠 阶段6: 工程化实践 (持续)

### 6.1 大数据处理

- [ ] Spark 基础 (PySpark)
- [ ] 分布式计算原理
- [ ] Hive/ClickHouse 数据查询

### 6.2 特征工程平台

- [ ] 特征存储 (Feature Store)
- [ ] 实时特征计算
- [ ] 特征版本管理

### 6.3 模型服务

- [ ] 模型序列化 (ONNX, TorchScript)
- [ ] 模型服务框架 (TensorFlow Serving, Triton)
- [ ] A/B 测试
- [ ] 线上监控

### 6.4 向量检索

- [ ] Faiss 向量检索
- [ ] Milvus 向量数据库
- [ ] ANN 近似最近邻算法

```python
import faiss
import numpy as np

# Faiss 示例
dimension = 128
n_items = 1000000

# 构建索引
index = faiss.IndexFlatIP(dimension)  # 内积相似度
item_embeddings = np.random.randn(n_items, dimension).astype('float32')
faiss.normalize_L2(item_embeddings)  # 归一化
index.add(item_embeddings)

# 查询
query = np.random.randn(1, dimension).astype('float32')
faiss.normalize_L2(query)
distances, indices = index.search(query, k=10)  # 返回top-10
```

---

## 📚 推荐书单总结

### 入门必读
1. 《Python编程：从入门到实践》
2. 《利用Python进行数据分析》
3. 《机器学习》(周志华)
4. 《推荐系统实践》(项亮)

### 进阶提升
1. 《流畅的Python》
2. 《统计学习方法》(李航)
3. 《深度学习推荐系统》(王喆)
4. 《深度学习》(花书)

### 论文必读
1. YouTube推荐系统论文
2. Wide & Deep
3. DeepFM
4. DIN/DIEN
5. BERT4Rec

---

## 💡 学习建议

> [!TIP]
> 作为有经验的Java开发者，你有很多优势可以利用！

### 优势利用
1. **Java工程经验** → 快速掌握Python工程化
2. **编程思维** → 算法实现更快上手
3. **系统设计能力** → 理解推荐系统架构

### 学习方法
1. **边学边练**：每个知识点都要动手实现
2. **项目驱动**：用当前项目(mini-recommend)作为练习场
3. **论文+代码**：重要模型要读论文+复现代码
4. **Kaggle实战**：参加推荐相关竞赛

### 时间规划

```
Month 1-2: Python基础 + 数据科学基础
Month 3-4: 机器学习 + 推荐系统基础
Month 5-6: 深度学习推荐
Month 7+: 工程化 + 持续深入
```

---

## ✅ 学习打卡表

使用此表追踪学习进度：

| 日期 | 学习内容 | 时长 | 笔记/收获 |
|------|----------|------|-----------|
| 2025-12-25 | 开始学习Python | - | 创建学习路线 |
| | | | |
| | | | |

---

> 📝 **更新日志**
> - 2025-12-25: 初始版本创建

**祝学习顺利！有任何问题随时讨论！** 🚀
