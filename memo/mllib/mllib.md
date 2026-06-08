# Apache Spark MLlib 架构解析（中文）

## 1. 概述

Apache Spark MLlib 是 Spark 的机器学习库，旨在提供简单、可扩展且适用于大规模数据处理的机器学习工具。它主要包含两套 API：
1.  **`org.apache.spark.mllib` (RDD API)**：基于弹性分布式数据集 (RDD) 的原始 API，目前已进入维护模式。
2.  **`org.apache.spark.ml` (DataFrame API)**：基于 Spark SQL DataFrame 的高级 API，是目前推荐使用的主力接口，提供了更强的抽象能力和管道化 (Pipeline) 支持。

本教程将重点聚焦于 `spark.ml` 包的结构、核心概念（尤其是 Pipeline 机制）以及关键算法。

## 2. 目录结构分析

### 2.1 `mllib/` 目录（底层 RDD API）
`mllib/` 目录（路径：`/Users/kiya/Documents/Workstation/open-source/spark/mllib/src/main/scala/org/apache/spark/mllib`）包含了原始的机器学习实现，其特点是直接在 RDD 上操作。

主要子目录：
*   `api/`：核心 API 定义（如 `RDDBarrier`）。
*   `classification/`：分类算法（如 `LogisticRegressionWithLBFGS`）。
*   `clustering/`：聚类算法（如 `KMeans`、`LDA`）。
*   `linalg/`：线性代数基础（向量 `Vectors`、矩阵 `Matrices`）。
*   `optimization/`：优化算法（如 梯度下降、牛顿法）。
*   `regression/`：回归算法。
*   `feature/`：特征工程（如 TF-IDF、StandardScaler）。
*   `evaluation/`：评估指标（如 `BinaryClassificationMetrics`）。

### 2.2 `mllib-local/` 目录（本地线性代数）
`mllib-local/` 目录（路径：`/Users/kiya/Documents/Workstation/open-source/spark/mllib-local/src/main/scala/org/apache/spark/ml/linalg`）提供了可以在本地 JVM 内存中运行的线性代数工具，不依赖分布式计算。

主要文件：
*   `Vectors.scala`：本地向量的抽象与实现。
*   `Matrices.scala`：本地矩阵的抽象与实现。
*   `BLAS.scala`：基础线性代数子程序 (Basic Linear Algebra Subprograms) 的实现。

### 2.3 `mllib/` 目录（高级 `spark.ml` 包）
`spark.ml` 包位于 `mllib/` 目录下的 `org.apache.spark.ml` 路径（完整路径：`/Users/kiya/Documents/Workstation/open-source/spark/mllib/src/main/scala/org/apache/spark/ml`），是当前主流的机器学习 API。

主要子目录结构：
*   `param/`：参数定义与验证（`Params` trait 是所有算法的基础）。
*   `PipelineStage.scala`：管道阶段的基类。
*   `Estimator.scala`：估计器抽象。
*   `Transformer.scala`：转换器抽象。
*   `Model.scala`：模型抽象。
*   `Predictor.scala`：预测器抽象（继承自 Estimator）。
*   `evaluation/`：**评估器**实现（二分类、多分类、回归、聚类评估器）。
*   `classification/`：**分类算法**实现。
*   `regression/`：**回归算法**实现。
*   `clustering/`：**聚类算法**实现。
*   `feature/`：**特征工程**算法。
*   `tuning/`：**调参工具**（如 `CrossValidator`、`TrainValidationSplit`）。
*   `util/`：工具类（如 `MLWriter`、`MLReader` 用于模型持久化）。

## 3. 核心概念解析：Pipeline 机制

`spark.ml` 的核心设计哲学是基于 **Pipeline** 的工作流。所有的数据处理和机器学习步骤都可以被组织成一条线性的“流水线”。

### 3.1 三大抽象类

*   **`PipelineStage`**：管道中的基本单位。它定义了 `transformSchema` 方法，用于校验和推导 DataFrame 的列结构（Schema）。

*   **`Transformer` (转换器)：
    *   **作用**：将一个 DataFrame 转换成另一个 DataFrame（不改变行数，通常增加列）。
    *   **核心方法**：`transform(dataset: Dataset[_]): DataFrame`。
    *   **示例**：`RegexTokenizer` 将文本列转换为词向量列；`Model` 类的父类。

*   **`Estimator` (估计器)：
    *   **作用**：在训练数据上拟合出一个 `Model`（或 `Transformer`）。
    *   **核心方法**：`fit(dataset: Dataset[_]): M`（其中 `M` 是 `Model` 类型）。
    *   **示例**：`LogisticRegression` 是一个 Estimator，`fit` 后会返回一个 `LogisticRegressionModel`（继承自 `Model[LogisticRegressionModel]`）。

*   **`Evaluator` (评估器)：
    *   **作用**：根据 `DataFrame` 中的真实标签和预测结果，计算模型性能指标（如 AUC、准确率）。
    *   **核心方法**：`evaluate(dataset: Dataset[_]): Double`。

### 3.2 Pipeline 工作流

1.  **定义阶段**：按顺序组织 `PipelineStage`（包括 `Transformer` 和 `Estimator`）。
2.  **训练阶段**：调用 `Pipeline.fit(dataframe)`。
    *   依次执行每个 `Estimator` 的 `fit` 操作，将其转换为对应的 `Transformer`（即 `Model`）。
    *   所有中间阶段的 `Transformer` 和训练得到的 `Transformer` 被组合成一个 **`PipelineModel`**。
3.  **预测阶段**：调用 `PipelineModel.transform(testDataframe)`。
    *   数据流会严格按照流水线的顺序，依次通过每个 `Transformer`，最终输出包含预测结果的 DataFrame。

**代码示例（源自源码 `Pipeline.scala`）：**

```scala
class Pipeline extends Estimator[PipelineModel] {
  val stages: Param[Array[PipelineStage]] = ...

  override def fit(dataset: Dataset[_]): PipelineModel = {
    // 复制阶段列表
    val stagesToUse = ...
    // 依次执行 fit
    var curDataset = dataset
    val transformers = ListBuffer[Transformer]()
    for (stage <- stagesToUse) {
      curDataset match {
        case estimator: Estimator[_] => ...
          val model = estimator.fit(curDataset)
          transformers += model
          curDataset = model.transform(curDataset)
        case transformer: Transformer => ...
          curDataset = transformer.transform(curDataset)
          transformers += transformer
      }
    }
    new PipelineModel(uid, transformers.toArray)
  }
}
```

## 4. 关键算法模块

### 4.1 特征工程 (`feature`)

*   **`Tokenizer`**：文本分词（如 `RegexTokenizer`）。
*   **`HashingTF` / `IDF`**：文本特征提取（词频/逆文档频率）。
*   **`StandardScaler` / `MinMaxScaler` / `MaxAbsScaler`**：数值特征归一化。
*   **`StringIndexer` / `IndexToString`**：类别标签与索引的相互转换。
*   **`VectorAssembler`**：将多个列合并成一个特征向量列。
*   **`OneHotEncoder`**：将类别索引转换为独热编码向量。

### 4.2 分类与回归 (`classification` / `regression`)

这些算法通常同时存在于 `classification` 和 `regression` 目录，且大多继承自 `Predictor`。

*   **逻辑回归 (`LogisticRegression`)**：经典的二分类和多分类算法。
*   **决策树 (`DecisionTreeClassifier` / `DecisionTreeRegressor`)**：基于树结构进行决策。
*   **随机森林 (`RandomForestClassifier` / `RandomForestRegressor`)**：集成多棵决策树。
*   **梯度提升树 (GBT, `GBTClassifier` / `GBTRegressor`)**：另一种强大的集成算法。
*   **支持向量机 (`LinearSVC`)**：支持向量机分类器。
*   **朴素贝叶斯 (`NaiveBayes`)**：基于概率的分类算法。
*   **FM (Factorization Machines) 分类器/回归器 (`FMClassifier` / `FMRegressor`)**：能捕捉特征交互的算法。

### 4.3 聚类 (`clustering`)

*   **K-Means (`KMeans`)**：经典的 K 均值聚类。
*   **二分 K-Means (`BisectingKMeans`)**：一种层次聚类变体。
*   **高斯混合模型 (`GaussianMixture`)**：基于概率模型的聚类。

### 4.4 调参与优化 (`tuning`)

`spark.ml` 提供了强大的超参数调优工具：

*   **`CrossValidator`**：交叉验证。将数据集划分为 K 折，循环进行训练和评估，最终选出最佳参数。
*   **`TrainValidationSplit`**：训练验证集划分。更快的一种调参方式，将数据划分为训练集和验证集。

## 5. 架构优势总结

1.  **声明式 API**：用户只需定义数据转换的顺序，Spark 负责底层的分布式计算逻辑。
2.  **类型安全与惰性求值**：利用 Scala 的语言特性，在提交 Job 前检查 Pipeline 结构。
3.  **Schema 推导**：`transformSchema` 方法确保了数据在 Pipeline 中流动时，列的类型和名称始终保持一致性。
4.  **统一性**：无论算法多么复杂，其训练流程（`fit`）和预测流程（`transform`）都遵循统一的模式。
5.  **可持久化**：内置的 `MLWriter` 和 `MLReader` 允许用户轻松保存和加载训练好的模型和 Pipeline。