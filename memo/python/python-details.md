# PySpark 核心子模块详解

本节将深入分析 `python/pyspark/` 目录下的核心子模块功能与关键实现。

## 1. `pyspark/core` (核心)

**功能概述**：实现 Apache Spark 的基础核心抽象，包括 RDD (Resilient Distributed Dataset) 计算模型、DAG 调度、任务分发与执行逻辑。这是 Spark 引擎的底层根基。

**关键类与文件**：
- `_rdd.py`：封装 RDD 的 Python 实现，是所有分布式数据集操作的起点。
- `context.py` (`SparkContext`)：Spark 应用的入口点，负责初始化配置、创建 RDD 以及与集群管理器通信。
- `partition.py`：定义了数据分片策略（如 `HadoopPartition`），决定数据如何被切分和并行处理。
- `rdd.py`：包含 `RDD` 类的核心逻辑，如 `map`, `filter`, `collect` 等转换与行动操作。
- `job.py` & `dagscheduler.py`：将逻辑 DAG 分解为物理执行计划（Stage 和 Task）并提交给集群。

## 2. `pyspark/sql` (SQL 与结构化数据)

**功能概述**：提供 DataFrame 和 Dataset API，支持 SQL 查询、优化执行以及与 Pandas 的深度互操作。是目前官方推荐的主要使用接口。

**关键类与文件**：
- `session.py` (`SparkSession`)：统一的编程入口，替代早期的 `SQLContext` 和 `HiveContext`，管理catalog和执行引擎。
- `dataframe.py` (`DataFrame`)：类似 Pandas 的表格数据结构抽象，支持丰富的列操作与条件筛选。
- `functions.py`：内置函数库（UDFs、窗口函数、聚合函数等），如 `concat_ws`, `row_number`, `to_json`。
- `connect/`：Spark Connect 协议实现，允许客户端通过 gRPC 远程连接 Spark 集群，实现解耦执行。

## 3. `pyspark/ml` (结构化机器学习)

**功能概述**：基于 DataFrame 的机器学习 (ML) 库。提供统一的数据预处理、特征工程、模型训练与评估流程，完全兼容 Spark SQL 的优化引擎。

**关键类与文件**：
- `pipeline.py`：包含 `Pipeline`, `PipelineModel`，用于构建复杂的机器学习工作流。
- `feature.py`：特征处理工具，如 `VectorAssembler`, `StandardScaler`, `StringIndexer`。
- `classification.py` & `regression.py`：分类与回归算法实现（如 `LogisticRegression`, `GBTClassifier`）。

## 4. `pyspark/streaming` (流计算)

**功能概述**：支持 DStream (Discretized Streams) API，用于处理实时数据流（当前版本已标记为 Legacy，Structrued Streaming 为其演进方向）。

**关键类与文件**：
- `dstream.py` (`DStream`)：核心流处理抽象，基于微批处理（micro-batch）模型。
- `kafka.py`：与 Kafka 集成，提供 `KafkaUtils` 创建 Kafka 输入流。

## 5. `pyspark/ml` 与 `pyspark/mllib` 的关系

- **`pyspark/ml`**：当前的官方主推库（DataFrame-based）。
- **`pyspark/mllib`**：历史遗留代码库（基于 RDD），已不再积极维护，功能已逐步迁移到 `ml`。

## 6. `pyspark/pandas` (Pandas API on Spark)

**功能概述**：实现了 Pandas 的 API 兼容层，让熟悉 Pandas 的用户能无缝迁移到大规模分布式计算环境。

**核心实现**：
- 利用 Spark 的分布式计算能力模拟 Pandas 的单节点行为。
- 提供了类似 `pandas.DataFrame` 的接口，同时保持了 Spark 的容错与并行优势。

## 7. 其他关键模块

- **`pyspark/worker.py`**：Python 进程在 Worker 节点上的执行器，负责接收任务序列化对象、执行 Python UDF 并返回结果。
- **`pyspark/serializers.py`**：实现 PySpark 与 JVM 之间的数据序列化逻辑（如 `pickle`, `marshal`，以及高效的 `CythonSerializer`）。