# PySpark ML 目录解析

`pyspark/ml` 目录是 Spark 机器学习库 (MLlib) 的主包，提供了高级的、管道 (Pipeline) 风格的 API。

## 主要目的
为机器学习工程师和数据科学家提供构建、训练和评估机器学习模型的工具。它构建在 RDD API 之上（虽然新版本也在逐步迁移到 DataFrame-based API），并提供了一套统一的 API 来处理从特征工程到模型训练和评估的完整流程。

## 核心类与文件
*   **`pipeline.py`**: 实现了 `Pipeline` 和 `PipelineModel`，用于链接多个 Transformer 和 Estimator，形成一个机器学习工作流。
*   **`param/`**: 定义了复杂的参数管理框架，包括 `Param`、`ParamMap` 等，用于声明和验证算法的超参数。
*   **`feature.py`**: 包含大量特征处理工具，如 `VectorAssembler`, `StringIndexer`, `StandardScaler` 等。
*   **`classification.py`** / **`regression.py`** / **`clustering.py`**: 具体的机器学习算法实现。
*   **`tuning.py`**: 提供了模型选择和超参数调优的工具，如 `CrossValidator` 和 `TrainValidationSplit`。
*   **`evaluation.py`**: 提供了模型评估指标，如 `BinaryClassificationEvaluator`。
*   **`util.py`**: ML 相关的工具函数和辅助类。
*   **`base.py`**: 包含 `HasX` 混合类 (Mixin)，用于统一接口。
*   **`connect/`**: 新增的 Spark Connect 风格的 ML 接口实现。

## 与 JVM 的关系
`pyspark.ml` 模块直接对应 Scala 中的 `org.apache.spark.ml` 包。
1.  **算法实现**: 虽然 Python 端有大量的封装和工具代码，但核心的数学计算和分布式逻辑通常运行在 JVM 上（通过 Py4J 调用）。
2.  **Pipeline API**: Python 的 `PipelineStage` 类会被转换成对应的 `JavaPipelineStage` 并由 JVM 执行。
3.  **模型持久化**: 训练好的模型通常会被序列化为 Parquet 或其他格式，但底层模型数据经常与 JVM 中的模型结构一一对应。
