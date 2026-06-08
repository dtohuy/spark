# PySpark Core 目录解析

`pyspark/core` 目录包含了 Spark 核心功能的 Python 接口实现，它作为 Python 和底层 JVM 之间的桥梁。

## 主要目的
提供 Spark 最核心的分布式数据结构 RDD (Resilient Distributed Dataset) 的操作接口，以及控制整个 Spark 应用程序生命周期的核心组件（如 SparkContext）。这个目录下的代码主要负责将 Python 用户的操作转换为对底层 JVM 的调用，并处理 Python 和 Java 之间的数据序列化与反序列化。

## 核心类与文件
*   **`context.py` (SparkContext)**: Spark 功能的主要入口点。表示与 Spark 集群的连接，可用于创建 RDD 和广播变量。它负责初始化 JavaGateway，启动 JVM，并创建 JavaSparkContext (`jsc`)。
*   **`rdd.py` (RDD)**: 弹性分布式数据集，Spark 的基本抽象。Python 中的 RDD 是对底层 Java RDD 的包装。所有的转换 (transformations) 和动作 (actions) 最终都会映射到底层 Java 对象的操作上。
*   **`broadcast.py` (Broadcast)**: 广播变量，允许将一个只读的变量缓存在每台机器上，而不是随任务一起发送。
*   **`status.py` (StatusTracker)**: 提供了一个 API，用于监视作业和阶段 (stage) 的进度。
*   **`files.py` (SparkFiles)**: 用于解析和获取通过 `SparkContext.addFile()` 添加的文件的路径。

## 与 JVM 的关系
PySpark 的 Core 模块严重依赖于 Py4J 来与 JVM 通信：
1.  **网关 (Gateway)**: `SparkContext` 初始化时，会启动或连接到一个 Py4J `JavaGateway`。
2.  **包装器 (Wrappers)**: Python 的 `SparkContext` 内部持有 `org.apache.spark.api.java.JavaSparkContext` 的引用。类似地，Python 的 `RDD` 持有 `org.apache.spark.api.java.JavaRDD` 的引用。
3.  **序列化**: 当在 RDD 上使用 Python 函数 (如 `map(lambda x: x + 1)`) 时，PySpark 会将这些 Python 函数序列化并通过 Socket 或文件发送给 JVM，由 JVM 端的 Executor 启动 Python worker 进程来执行这些函数。
4.  **通信协议**: 数据在 Python 进程和 JVM 进程之间传递时（如 `collect()` 或 `parallelize()`），需要经过大量的序列化（主要使用 Pickle 或自定义序列化器，参考 `pyspark.serializers`）和反序列化操作。
