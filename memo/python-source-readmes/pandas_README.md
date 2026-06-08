# PySpark Pandas 目录解析

`pyspark/pandas` 目录实现了与 Pandas 的 API 兼容性层（最初称为 Koalas）。它允许用户使用类似 Pandas 的 API 来操作分布式 Spark 数据，同时利用 Spark 的分布式计算能力。

## 主要目的
降低从单机 Python (Pandas) 迁移到分布式 Spark 的学习成本。通过提供尽可能一致的 API，它使得数据科学家能够轻松地将本地分析扩展到大规模集群上，同时保持代码的可用性。

## 核心类与文件
*   **`namespace.py`**: 定义了顶层的 `ps` (pyspark.pandas) 命名空间，并提供了大量与 Pandas 相对应的函数（如 `concat`, `merge`, `groupby`），确保用户可以像导入 `pandas` 一样导入 `pyspark.pandas`。
*   **`frame.py` (DataFrame)**: 对标 Pandas DataFrame 的实现。底层基于 PySpark 的 `DataFrame`，并在其上构建了 Pandas 兼容的接口。
*   **`series.py` (Series)**: 对标 Pandas Series 的实现。
*   **`indexes/`**: 实现了 Pandas 风格的索引（如 `DatetimeIndex`, `TimedeltaIndex`）。
*   **`config.py`**: 管理各种配置选项，控制 Pandas API 兼容性的行为。
*   **`internal.py` (InternalFrame)**: 核心的数据结构转换层，负责将 Pandas 风格的索引和列名转换为 Spark 底层的索引和列名。它处理内部元数据和管理 Spark DataFrame 的列结构。
*   **`utils.py`**: 包含了许多用于类型转换、数据处理和验证的工具函数。

## 与 JVM 的关系
Pandas 模块在架构上处于 PySpark SQL 模块之上：
1.  **依赖 Spark DataFrame**: `pyspark.pandas.DataFrame` 的核心是一个 `pyspark.sql.DataFrame`。所有的操作最终都会调用底层的 Spark SQL API。
2.  **延迟计算与优化**: 类似于 Spark DataFrame，pyspark.pandas 的操作也是惰性求值的（Lazy Evaluation）。一系列操作会被转换为底层的 Spark 逻辑计划，然后由 Catalyst 优化器进行优化。
3.  **转换开销**: 在 `ps` (Pandas API on Spark) 和 `spark` (Standard Spark) 之间进行转换（如 `to_spark()` 或 `to_pandas()`）时，会涉及大量数据的序列化/反序列化（通常使用 PyArrow 或 Pickle）。
4.  **性能警告**: 由于底层仍然是分布式计算，某些在 Pandas 上看起来很自然但效率低下的操作（如逐行操作 `apply`），在 Spark 上可能会非常缓慢。文档和工具会经常给出性能建议（"advisory" 或 "warning"）。
