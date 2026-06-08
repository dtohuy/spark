# Python API 内部实现 (Python API Internals)

此目录包含了支持 PySpark（Spark 的 Python API）的核心 Scala 代码。它充当了 JVM 环境（Scala/Java 核心）和 Python 进程之间的桥梁，负责进程间通信、数据序列化以及执行 Python UDF。

## 关键类 (Key Classes)

*   **`PythonRunner`**: 在 Executor 端的核心组件，负责启动 Python 工作进程（Worker Process），通过 Socket 管道将数据传递给 Python 进程执行，并读取返回的结果。
*   **`PythonRDD`**: 一种特殊的 RDD，它代表了在 Python 中定义并在 JVM 中触发执行的数据集。它负责将 Scala RDD 的数据传递给 Python UDF 进行计算。
*   **`PythonGatewayServer`**: 启动 Py4J 网关，允许 Python 客户端调用 Driver JVM 中的 Java/Scala 方法，这是 PySpark Driver 端与 JVM 通信的基础。
*   **`SerDeUtil` / `PythonPartitioner`**: 处理 JVM 与 Python 之间数据格式序列化/反序列化（例如将 Java 数据转换为 Python pickle 格式）和分区的工具类。
