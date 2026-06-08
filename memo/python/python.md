# Apache Spark Python (PySpark) 架构分析

本文档分析了 Apache Spark 项目中 Python 目录（PySpark）的结构和核心组件架构。主要涵盖 Python 与 JVM 之间的交互（基于 Py4J）、SparkSession 和 SparkContext 的架构，以及 `pyspark/core`, `pyspark/sql` 和 `pyspark/ml` 模块。

## 1. Python 与 JVM 的交互 (Py4J)

PySpark 的核心设计理念是复用 Spark 在 Scala/Java 中实现的核心执行引擎，同时为 Python 用户提供符合其习惯的 API。这种桥接是通过 [Py4J](https://www.py4j.org/) 实现的。

* **网关启动 (`java_gateway.py`)**: `launch_gateway` 函数负责启动底层的 Java 进程（通常是通过 `spark-submit` 脚本）。它通过环境变量传递配置，并在一个特殊的端口上建立一个监听服务。
* **ClientServer/JavaGateway**: 默认情况下（`PYSPARK_PIN_THREAD` 为 true），PySpark 使用 Py4J 的 `ClientServer` 模型。这允许双向通信并能在 JVM 和 Python 之间固定线程（pin thread），从而更好地支持多线程提交作业和回调。否则，使用标准的 `JavaGateway`。
* **对象代理**: PySpark 端的对象（如 `SparkContext`, `DataFrame`）往往只是对 JVM 端对应 Java 对象的一个轻量级代理。当我们在 Python 端调用例如 `df.count()` 时，PySpark 会通过 Py4J 网关将方法调用转发到 JVM，由 JVM 执行实际的计算，然后将结果返回给 Python。
* **回调 (Callback)**: 某些功能（如 Python UDFs 或是回调服务 `ensure_callback_server_started`）需要 JVM 主动调用 Python 代码。为此，PySpark 也会在 Python 端启动一个回调网关服务器，让 Java 代码可以执行 Python 逻辑。

## 2. SparkContext (`pyspark/core`)

`pyspark/core` 目录对应着 Spark 的核心基础 RDD（Resilient Distributed Dataset）API。

* **`context.py` (SparkContext)**:
  - `SparkContext` 是连接 Spark 集群的入口。
  - 初始化时，它会触发 `launch_gateway` 建立与 JVM 的连接。
  - 它在底层实例化并持有对 Java `org.apache.spark.SparkContext` 对象的引用（即 `self._jsc`）。
  - 提供创建 RDD 的方法（如 `parallelize`, `textFile`）、广播变量（Broadcast）和累加器（Accumulators）。
* **`rdd.py` (RDD)**:
  - RDD 是 Spark 的基本抽象。在 Python 中，`RDD` 类包装了 Java 的 `JavaRDD`。
  - **序列化 (Serialization)**: Python RDD 和 Java 之间的数据传输涉及大量的序列化。PySpark 默认使用 `pickle`（尤其是 CloudPickle）将 Python 对象序列化为字节流，传递给 Java，Java 端仅将其视为字节数组（byte array）。在 Executor 端执行 Python 函数时，再反序列化回 Python 对象进行计算。这就是 `serializers.py` 的关键作用。

## 3. SparkSession 与 DataFrame (`pyspark/sql`)

`pyspark/sql` 目录包含了 Spark SQL 和 DataFrame API 的实现，这是目前 PySpark 用户最常用的部分。

* **`session.py` (SparkSession)**:
  - `SparkSession` 是自 Spark 2.0 以来进行 DataFrame 操作的统一入口。
  - 它封装了 `SparkContext`，并且持有对底层 JVM `org.apache.spark.sql.SparkSession` (即 `self._jsparkSession`) 的引用。
  - 提供了创建 DataFrame、注册 UDFs（User Defined Functions）、访问 Catalog 和读取数据（`read` 属性返回 `DataFrameReader`）的方法。
* **`dataframe.py` (DataFrame)**:
  - Python 中的 `DataFrame` 主要是对 JVM 端 `Dataset<Row>` 的封装。
  - 大部分转换操作（Transformations，如 `select`, `filter`, `groupBy`）都只是调用 Py4J 代理对象的对应方法，构建底层的逻辑执行计划（Logical Plan）。
  - **惰性求值**: 像 Scala 一样，Python DataFrame 的操作也是惰性的。直到调用行动操作（Actions，如 `collect`, `show`）时，才会触发真正的计算任务提交给集群。
* **`column.py` 和 `functions.py`**:
  - 提供列操作表达式和大量内置的 SQL 函数。它们在底层也是构建 SQL 表达式树，交由 JVM 端的 Catalyst 优化器处理。

## 4. 机器学习库 (`pyspark/ml`)

`pyspark/ml` 目录包含了基于 DataFrame 的机器学习库。

* **Pipeline 架构**: 核心概念包括 `Transformer` (转换器，如特征提取/转换)、`Estimator` (评估器/算法，在数据上拟合生成模型) 和 `Pipeline` (将多个组件串联)。
* **包装器 (Wrapper)**: 与 SQL 类似，PySpark ML 算法实现主要在 Scala/Java 端。Python 端的算法类（如 `LogisticRegression`）继承自底层的 `JavaEstimator` 或 `JavaTransformer` 包装类（定义在 `wrapper.py` 中）。
* **参数 (Param)**: `param` 目录处理机器学习模型中的超参数配置。Python 端设置参数后，会同步到下层的 Java 对象中。
* 这保证了 Python 机器学习代码能够享受到由底层 JVM 执行引擎提供的高度优化和分布式计算能力，而不受到 Python 解释器性能（如 GIL）的限制。

## 总结

PySpark 的架构设计是 "Driver 端的代理 + Executor 端的 Python 工作进程 (Worker)" 结合体。在 Driver 端，Python API 通过 Py4J 高度依赖并委托给 JVM 对象管理元数据、任务调度和查询计划（Catalyst）。在 Executor 端，Spark 会启动 Python 工作进程（`worker.py`），通过 Socket 接收序列化好的 Python 函数和数据流，执行纯 Python 计算（如 UDF 或 RDD 的 `map` 操作），再将结果回传给 JVM。这种架构极大地降低了双语开发的维护成本，同时也使得 PySpark 能利用到 Spark 生态系统的所有优化。
