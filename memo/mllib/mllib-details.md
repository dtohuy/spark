# Spark MLlib 模块分析

## 目录结构概览
Spark 的机器学习库分为两个主要包：
- **`org.apache.spark.mllib`**：早期基于 RDD 的机器学习 API。在 Spark 3.0 中已进入维护模式（不再添加新功能）。
- **`org.apache.spark.ml`**：目前主推的基于 DataFrame 的机器学习 API，提供了 Pipeline（管道）的抽象概念。

---

## 1. `mllib` (基于 RDD 的旧 API，维护模式)
**主要功能**：提供基于 RDD 操作的分布式机器学习算法和工具类。由于 RDD API 的限制，其在处理复杂数据类型、与 SQL 集成和特征工程管道构建方面存在劣势。

**关键子目录及功能**：
- **`classification`**：**分类算法**。
    - 包括逻辑回归 (`LogisticRegressionWithLBFGS`)、SVM、朴素贝叶斯 (`NaiveBayes`)、决策树 (`DecisionTree`) 等（基于 RDD）。
- **`regression`**：**回归算法**。
    - 包含线性回归 (`LinearRegressionWithSGD`)、岭回归 (`RidgeRegression`)、Lasso 回归 (`LassoWithSGD`) 和 Isotonic 回归 (`IsotonicRegression`)。
- **`clustering`**：**聚类算法**。
    - 包含 K-Means (`KMeans`)、高斯混合模型 (`GaussianMixture`)、LDA (`LDA`)、Power Iteration Clustering (`PIC`) 和流式 K-Means (`StreamingKMeans`)。
- **`recommendation`**：**推荐算法**。
    - 基于交替最小二乘法 (ALS) 的协同过滤 (`ALS`)。
- **`tree`**：**基于树的算法**。
    - 决策树的底层实现，供 `classification` 和 `regression` 包调用。包含 `DecisionTree`, `RandomForest`, `GradientBoostedTrees`。
- **`linalg`**：**线性代数运算库**。
    - 提供向量 (`Vector`) 和矩阵 (`Matrix`) 类型（包括密集型和稀疏型）及其基础运算操作。
- **`optimization`**：**优化算法**。
    - 各种最优化算法实现，包括梯度下降法 (`GradientDescent`) 和 L-BFGS (`LBFGS`)，用于底层模型训练。
- **`fpm`**：**频繁模式挖掘 (Frequent Pattern Mining)**。
    - 包含 FP-Growth (`FPGrowth`)、PrefixSpan 等用于关联规则挖掘的算法。
- **`stat`**：**统计分析**。
    - 包括基本统计指标 (`MultivariateStatisticalSummary`)、假设检验 (如卡方检验 `ChiSqTest`) 等。
- **`evaluation`**：**模型评估指标**。
    - 分类评估 (`BinaryClassificationMetrics`, `MulticlassMetrics`)，回归评估 (`RegressionMetrics`)，排名评估 (`RankingMetrics`)。
- **`feature`**：**特征提取与转换**。
    - 词频-逆文档频率 (`TF-IDF`), Word2Vec 等（在 `ml` 包中更完善）。
- **`random`**：**随机数据生成**。
    - 用于生成满足各种分布的随机 RDD（如均匀分布、正态分布、泊松分布等）。
- **`util`**：工具类。例如加载 LIBSVM 数据的方法。
- **`api` / `pmml` / `rdd`**：API 定义、PMML (预测模型标记语言) 导出支持、核心 RDD 扩展。

---

## 2. `ml` (基于 DataFrame 的新 API，主推)
**主要功能**：提供基于 DataFrame 的机器学习高级 API，旨在构建实用的机器学习管道 (Pipelines)。这是 Spark 目前积极开发的库。它充分利用了 Catalyst 优化器和 DataFrame 统一 API，允许不同语言（Scala、Java、Python、R）共享相同的实现。

**关键子目录及功能**：
- **`classification`**：**分类算法**。
    - **逻辑回归**：`LogisticRegression` (支持二分类和多分类)。
    - **树模型分类**：决策树分类器 (`DecisionTreeClassifier`)、随机森林分类器 (`RandomForestClassifier`)、梯度提升树分类器 (`GBTClassifier`)。
    - **其他**：朴素贝叶斯 (`NaiveBayes`)、线性支持向量机 (`LinearSVC`)、多层感知机分类器 (`MultilayerPerceptronClassifier` - 见 `ann` 包)、One-vs-Rest 包装器。
- **`regression`**：**回归算法**。
    - **线性回归**：`LinearRegression` (支持 L1/L2 正则化)。
    - **广义线性回归**：`GeneralizedLinearRegression`。
    - **树模型回归**：决策树回归 (`DecisionTreeRegressor`)、随机森林回归 (`RandomForestRegressor`)、梯度提升树回归 (`GBTRegressor`)。
    - **其他**：保序回归 (`IsotonicRegression`)、生存回归 (`AFTSurvivalRegression`)。
- **`clustering`**：**聚类算法**。
    - K-Means (`KMeans`)。
    - 高斯混合模型 (`GaussianMixture`)。
    - 隐含狄利克雷分布 (`LDA` - 文本主题挖掘)。
    - 二分 K-Means (`BisectingKMeans`)。
- **`recommendation`**：**推荐系统**。
    - 基于 ALS 的矩阵分解协同过滤 (`ALS`)。
- **`tree`**：**基于树的算法核心实现**。
    - 与 `mllib` 包类似，包含树的节点定义、信息增益计算、分裂逻辑，为 `ml` 包下的 `DecisionTree`, `RandomForest`, `GBT` 提供底层实现。
- **`feature`**：**特征提取、转换和选择** (极为核心，构成 Pipeline 的主体)。
    - **特征提取**：TF-IDF, Word2Vec, CountVectorizer.
    - **特征转换**：Tokenizer (分词), StopWordsRemover, NGram, Binarizer (二值化), PCA (主成分分析), PolynomialExpansion, StringIndexer, IndexToString, OneHotEncoder, VectorAssembler, StandardScaler, MinMaxScaler, MaxAbsScaler, Bucketizer.
    - **特征选择**：VectorSlicer, RFormula (支持 R 语言风格的公式), ChiSqSelector.
- **`evaluation`**：**模型评估与评估器**。
    - 用于超参数调优的 `Evaluator` 接口。包含 `BinaryClassificationEvaluator` (ROC 面积等), `MulticlassClassificationEvaluator` (准确率、F1等), `RegressionEvaluator` (RMSE, MAE等), `ClusteringEvaluator` (轮廓系数)。
- **`tuning`**：**超参数调优**。
    - 交叉验证 (`CrossValidator`)。
    - 训练-验证切分 (`TrainValidationSplit`)。
- **`param`**：**参数管理系统**。
    - 提供统一的超参数管理 API，`ParamMap` 机制，允许外部动态覆盖 `Transformer` 和 `Estimator` 的默认参数。
- **`stat`**：**统计学方法**。
    - 描述性统计 (`Summarizer`)、假设检验 (`ChiSquareTest`, `KolmogorovSmirnovTest`)、相关性分析 (`Correlation`)。
- **`linalg`** / `optim` / `util`：**基础设施支持**。
    - 线性代数类型、优化器接口和工具类。
- **`image`** / `fpm` / `ann`：**其他特定领域**。
    - 图像数据处理、频繁模式挖掘（FPGrowth, PrefixSpan 等在 `ml` 下也有基于 DataFrame 的包装器）、人工神经网络（如 MultilayerPerceptron）。
- **`python` / `r`**：为 PySpark ML 和 SparkR 提供的包装器。
- **`source`**：数据源支持，例如 `libsvm` 格式的 DataFrame 读写器。

### 核心抽象概念 (存在于 `ml/` 或 `ml/Pipeline` 中)：
- **`Transformer` (转换器)**：一种可以将一个 DataFrame 转化为另一个 DataFrame 的算法。例如 `VectorAssembler` (合并列) 和训练好的 `Model` (将特征转换为预测结果)。通过调用 `transform()` 方法实现。
- **`Estimator` (估计器)**：一种可以拟合 (`fit()`) 在 DataFrame 上以产生 `Transformer` (`Model`) 的算法。例如 `LogisticRegression` (学习参数以产生 `LogisticRegressionModel`)。
- **`Pipeline` (管道)**：一个包含多个 `Transformer` 和 `Estimator` 序列的集合，能够按照既定顺序组合整个机器学习工作流。
- **`Evaluator` (评估器)**：用于计算模型在留出测试集上的性能指标（见 `evaluation` 包）。