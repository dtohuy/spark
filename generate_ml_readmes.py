import os

BASE_DIR = "/Users/kiya/Documents/Workstation/open-source/spark"

content_map = {
    # mllib
    "mllib": {
        "desc": "本目录包含 Spark MLlib (Machine Learning Library) 的核心源码实现。MLlib 是 Spark 的机器学习库，提供了从数据预处理、特征工程到模型训练、评估的全套算法支持。它主要包含两大套 API：基于 RDD 的旧版 API (mllib) 和基于 DataFrame/Dataset 的新版 API (ml)。",
        "subdirs": {
            "classification": "本目录实现了各类分类算法。分类是监督学习的一种，用于预测离散标签。关键实现包括：\n- `LogisticRegression`: 逻辑回归，一种经典的二分类算法。\n- `DecisionTreeClassifier`: 决策树分类器，易于解释和可视化。\n- `RandomForestClassifier`: 随机森林分类器，集成多棵决策树以提高泛化能力。\n- `GBTClassifier`: 梯度提升树分类器，通过迭代残差拟合来提升性能。\n- `NaiveBayes`: 朴素贝叶斯分类器，基于贝叶斯定理的概率分类器。\n- `SVM`: 支持向量机分类器（已在较新版本中移除）。",
            "clustering": "本目录实现了无监督聚类算法。聚类是将数据分组成相似样本的集合。关键实现包括：\n- `KMeans`: K-Means 聚类，最广泛使用的聚类算法之一，通过迭代寻找 K 个中心点。\n- `GaussianMixture`: 高斯混合模型 (GMM)，假设数据由多个高斯分布混合生成。\n- `LDA`: 潜在狄利克雷分配，经典的主题建模算法。\n- `PowerIterationClustering`: 幂迭代聚类 (PIC)，用于大规模图聚类。",
            "evaluation": "本目录提供了用于评估机器学习模型性能的指标和工具。关键实现包括：\n- `BinaryClassificationMetrics`: 二分类评估指标，如 AUC、PR 曲线。\n- `RegressionMetrics`: 回归模型评估指标，如 MSE、RMSE、R-squared。\n- `MulticlassMetrics`: 多分类评估指标。\n- `RankingMetrics`: 排序模型评估指标，如 NDCG、MAP。",
            "feature": "本目录实现了特征工程相关的工具。关键实现包括：\n- `HashingTF`: 哈希 TF，将文本映射为固定长度的特征向量。\n- `IDF`: 逆文档频率，计算词的重要性。\n- `StandardScaler`: 标准化，将特征转为均值0方差1。\n- `Normalizer`: 归一化，将特征向量转为单位范数。\n- `PCA`: 主成分分析，用于降维。",
            "fpm": "本目录实现了频繁模式挖掘 (Frequent Pattern Mining) 算法。关键实现包括：\n- `FPGrowth`: 关联规则挖掘算法，通过两次扫描数据构建 FP-Growth 树以高效发现频繁项集。",
            "linalg": "本目录实现了分布式线性代数操作，特别是矩阵和向量的表示与基本运算。\n- `BLAS`: 低级 BLAS (Basic Linear Algebra Subprograms) 接口封装。\n- `Matrices`: 矩阵实现（如稀疏矩阵 `CompressedSparseMatrix`）。\n- `Vectors`: 向量实现（如稀疏向量 `SparseVector`）。",
            "optimization": "本目录实现了各类优化算法，是机器学习模型训练的核心。关键实现包括：\n- `GradientDescent`: 梯度下降优化器。\n- `LBFGS`: Limited-memory BFGS 算法。\n- `Updater`: 权重更新规则，如 L1/L2 正则化。",
            "random": "本目录提供了生成随机数据的工具，常用于模型初始化和数据增强。\n- `RandomRDDs`: 生成随机 RDD。",
            "regression": "本目录实现了回归算法。回归用于预测连续值。关键实现包括：\n- `LinearRegression`: 线性回归。\n- `DecisionTreeRegressor`: 决策树回归。\n- `RandomForestRegressor`: 随机森林回归。\n- `GBTRegressor`: 梯度提升回归。",
            "stat": "本目录提供了统计分析和检验工具。\n- `Statistics`: 统计核心类，提供相关性分析、假设检验等。\n- `test`: 包含卡方检验等统计假设检验实现。\n- `correlation`: 相关系数计算（如皮尔逊、斯皮尔曼）。",
            "tree": "本目录实现了决策树模型的相关类和配置。\n- `configuration`: 树的配置参数（如最大深度、最小实例数）。\n- `impurity`: 不纯度度量（如基尼不纯度、熵）。\n- `model`: 决策树模型的数据结构（如 `DecisionTreeModel`）。",
            "util": "包含 MLlib 工具类，如模型加载、保存接口等。",
        }
    },
    "ml": {
        "desc": "本目录包含 Spark ML (Machine Learning Pipelines) 的核心源码实现。ML 是基于 DataFrame 的高层次机器学习 API，引入了 Pipeline 概念，将多个转换器 (Transformer) 和评估器 (Estimator) 串联成工作流。相比 RDD-based 的 MLLib，ML 提供了更统一的 API、更强大的优化器 (Catalyst & Tungsten) 以及更好的易用性。",
        "subdirs": {
            "ann": "本目录实现了人工神经网络 (Artificial Neural Network) 相关的实现细节。\n- `Layer`: 神经网络层的定义。\n- `LossFunction`: 损失函数定义。",
            "attribute": "本目录用于处理 DataFrame 中列的元数据属性。\n- `AttributeGroup`: 属性组定义。\n- `AttributeType`: 属性类型定义（如数值型、类别型）。",
            "classification": "本目录实现了 ML Pipeline 的分类算法。\n- `Classifier`: 分类器抽象基类。\n- `LogisticRegression`: DataFrame 版本的逻辑回归。\n- `DecisionTreeClassifier`: DataFrame 版本的决策树。\n- `RandomForestClassifier`, `GBTClassifier`: 集成树模型。\n- `LinearSVC`: 线性支持向量分类器。\n- `OneVsRest`: One-vs-Rest 多分类策略。",
            "clustering": "本目录实现了 ML Pipeline 的聚类算法。\n- `KMeans`, `BisectingKMeans`, `GaussianMixture`, `LDA`: 与 MLlib 中的对应算法接口。",
            "evaluation": "本目录实现了 ML Pipeline 的评估器。\n- `BinaryClassificationEvaluator`, `MultiClassClassificationEvaluator`, `RegressionEvaluator`, `ClusteringEvaluator`: 用于自动搜索最优超参数。",
            "feature": "本目录是 ML Pipeline 中最重要的模块之一，负责特征预处理。几乎涵盖了所有特征工程算子：\n- `Tokenizer`, `RegexTokenizer`: 分词。\n- `StopWordsRemover`: 停用词移除。\n- `CountVectorizer`, `HashingTF`: 文本特征提取。\n- `IDF`, `StandardScaler`, `MinMaxScaler`, `MaxAbsScaler`: 数值特征缩放。\n- `StringIndexer`, `OneHotEncoder`: 类别特征编码。\n- `VectorAssembler`: 特征向量合并。\n- `PCA`, `Word2Vec`, `RFormula`: 高级特征转换与选择。",
            "fpm": "本目录实现了 ML Pipeline 版本的频繁模式挖掘。\n- `FPGrowth`, `PrefixSpan`: 关联规则挖掘。",
            "image": "本目录提供了图像数据处理的支持。\n- `ImageSchema`: 定义了 Spark 读取图像数据后的 DataFrame Schema。\n- `HadoopUtils`: Hadoop 兼容的图像工具。",
            "linalg": "本目录将线性代数类型映射为 Spark SQL 类型，使其能在 DataFrame 中传输。\n- `VectorUDT`, `MatrixUDT`: 用户定义类型 (UDT) 实现。",
            "optim": "本目录实现了优化算法的核心逻辑和聚合器。\n- `WeightedLeastSquares`: 加权最小二乘法实现。\n- `aggregator`: 包含 `BinaryLogisticBlockAggregator` 等用于并行计算梯度的类。",
            "param": "本目录定义了 ML 模型的参数框架。\n- `params.scala`: 包含 `Params` trait，所有 ML 算法的父接口。",
            "pipeline": "本目录定义并实现了 ML Pipeline 的核心概念。\n- `Pipeline`: 将多个 Stage 连接成工作流。\n- `PipelineStage`: Pipeline 中的阶段基类。",
            "recommendation": "本目录实现了推荐系统算法。\n- `ALS`: 交替最小二乘法 (Alternating Least Squares)，用于协同过滤。",
            "regression": "本目录实现了 ML Pipeline 的回归算法。\n- `LinearRegression`, `GeneralizedLinearRegression`: 线性/广义线性回归。\n- `DecisionTreeRegressor`, `RandomForestRegressor`, `GBTRegressor`: 树模型回归。",
            "source": "本目录定义了 ML 数据源。\n- `libsvm`: LibSVM 格式数据源。\n- `image`: 图像数据源。",
            "stat": "本目录提供了统计检验工具的 Pipeline 接口。\n- `Correlation`, `ChiSquareTest`, `ANOVATest`: 统计方法。",
            "tree": "本目录定义了树模型（分类、回归、聚类）的共享逻辑。\n- `impl`: 核心决策树实现（递归分裂）。\n- `treeParams.scala`: 树通用参数。",
            "tuning": "本目录提供了模型选择和超参数调优的工具。\n- `CrossValidator`: 交叉验证。\n- `TrainValidationSplit`: 训练集验证集划分验证。\n- `ParamGridBuilder`: 参数网格构建器。",
            "util": "本目录包含了 ML 模块的工具类。\n- `ReadWrite`: 模型读写通用逻辑。\n- `SchemaUtils`: DataFrame Schema 工具。\n- `Identifiable`: 赋予模型唯一 ID。",
        }
    },
    "mllib-local": {
        "desc": "本目录包含 Spark MLlib 本地线性代数库，与主 mllib/streaming 模块解耦，专门用于不需要分布式特性的本地数学运算（如 `ml/linalg` 的实现）。",
        "subdirs": {
            "linalg": "本目录实现了高效的本地线性代数原语。\n- `Vectors`: 本地向量实现（dense/sparse）。\n- `Matrices`: 本地矩阵实现（dense/sparse）。\n- `BLAS`: 底层 BLAS 操作封装，调用 netlib-java。",
        }
    },
    "streaming": {
        "desc": "本目录包含 Spark Streaming 的核心源码实现。Spark Streaming 是 Spark 的流处理扩展，它将实时数据流切分为微批次 (Micro-batch) 进行处理，实现了\"Exactly-Once\"语义，并复用 Spark Core 的高度容错和分布式计算能力。",
        "subdirs": {
            "api": "本目录提供了 Streaming 的跨语言 API 封装。\n- `java`: Java Streaming API 实现。\n- `python`: PySpark Streaming API (PysparkStreamListener 等)。",
            "dstream": "本目录是 Spark Streaming 的核心，实现了离散流 (DStream) 抽象。每个 DStream 代表一个连续的时间数据流。\n- `DStream`: 核心抽象类。\n- `InputDStream`: 输入流基类。\n- `ReceiverInputDStream`: 基于 Receiver 的数据摄入。\n- `MapPartitionedDStream`, `ForEachDStream`: 通用转换算子。\n- `WindowedDStream`: 窗口操作。",
            "receiver": "本目录实现了 Receiver，用于从各类数据源（如 Kafka、Flume、Socket）接收数据。\n- `Receiver`: Receiver 抽象基类。\n- `ReceiverSupervisor`: 管理 Receiver 运行。\n- `BlockGenerator`: 将数据块写入到 Executor 内存。",
            "scheduler": "本目录实现了流处理任务的调度和追踪。\n- `JobScheduler`: 核心调度器，管理批处理时间。\n- `JobGenerator`: 生成待处理的 Jobs。\n- `ReceiverTracker`: 追踪所有 Receiver 的状态。\n- `ExecutorAllocationManager`: 动态管理 Executor 数量。",
            "ui": "本目录实现了 Spark Streaming Web UI 的渲染逻辑。\n- `StreamingTab`: Streaming UI 标签页。\n- `BatchPage`: 批次详情页面。",
            "util": "本目录提供了 Streaming 专用工具。\n- `StateMap`: 维护有状态操作的状态。\n- `RecurringTimer`: 定时器。",
            "rdd": "本目录包含 Streaming 专用的 RDD 操作逻辑。",
        }
    },
    "graphx": {
        "desc": "本目录包含 Spark GraphX 的核心源码实现。GraphX 是 Spark 的图计算 API，提供了抽取 (Pregel)、PageRank、连通分量等图算法，并在统一的 API 下实现了 ETL (抽取) 和探索性分析。",
        "subdirs": {
            "impl": "本目录包含了 GraphX 核心数据结构的底层实现细节。\n- `GraphImpl`: Graph 类的核心实现。\n- `EdgePartition`: 边分区数据结构。\n- `VertexRDDImpl`: 顶点 RDD 实现。\n- `RoutingTablePartition`: 路由表分区。",
            "lib": "本目录实现了图分析算法库。\n- `PageRank`: PageRank 链接分析算法。\n- `TriangleCount`: 三角形计数算法。\n- `ConnectedComponents`: 连通分量算法。\n- `StronglyConnectedComponents`: 强连通分量算法。\n- `ShortestPaths`: 最短路径算法。\n- `SVDPlusPlus`: 矩阵分解推荐算法变种。",
            "util": "本目录包含了 GraphX 工具类。\n- `GraphGenerators`: 随机图生成器。\n- `collection`: GraphX 专用集合类。",
        }
    }
}

def generate_readmes(base_dir, source_root, target_root):
    full_source_root = os.path.join(base_dir, source_root)
    full_target_root = os.path.join(base_dir, target_root)

    # Create root README if needed
    root_info = content_map.get(os.path.basename(target_root.rstrip('/').split('/')[-1])) or \
                content_map.get(os.path.basename(target_root.split('/')[-1]))

    os.makedirs(full_target_root, exist_ok=True)

    # Get all subdirectories in source
    for item in os.listdir(full_source_root):
        full_item_path = os.path.join(full_source_root, item)
        if not os.path.isdir(full_item_path):
            continue

        relative_path = os.path.join(target_root, item)
        os.makedirs(os.path.join(base_dir, relative_path), exist_ok=True)

        readme_path = os.path.join(base_dir, relative_path, "README.md")
        with open(readme_path, "w", encoding="utf-8") as f:
            f.write(f"# {item} 模块\n\n")
            f.write(f"## 模块描述\n")

            # Find info for this item
            info = None
            for top_key, top_val in content_map.items():
                if isinstance(top_val, dict) and 'subdirs' in top_val and item in top_val['subdirs']:
                    info = top_val['subdirs'][item]
                    break

            if not info:
                # Try to fallback to root desc
                f.write(f"此目录对应 Spark 源码 `{source_root}/{item}`，包含了该模块的主要实现。\n")
            else:
                f.write(f"{info}\n")

            f.write(f"\n---\n*Generated by Claude Code for {source_root}*\n")

for source, target in [
    ("mllib/src/main/scala/org/apache/spark/mllib", "memo/mllib-source-readmes/mllib"),
    ("mllib/src/main/scala/org/apache/spark/ml", "memo/mllib-source-readmes/ml"),
    ("mllib-local/src/main/scala/org/apache/spark/ml/linalg", "memo/mllib-source-readmes/mllib-local/linalg"),
    ("streaming/src/main/scala/org/apache/spark/streaming", "memo/streaming-source-readmes/streaming"),
    ("graphx/src/main/scala/org/apache/spark/graphx", "memo/graphx-source-readmes/graphx")
]:
    generate_readmes(BASE_DIR, source, target)

print("All READMEs generated successfully.")