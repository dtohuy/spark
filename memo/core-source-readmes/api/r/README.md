# R API 内部实现 (R API Internals)

此目录包含了支持 SparkR（Spark 的 R 语言 API）的 Scala 核心代码。类似于 Python API 目录，它处理 JVM 与后台 R 进程之间的交互。

## 关键类 (Key Classes)

*   **`RRunner`**: 在 Executor 端启动并管理 R 进程的类，负责通过管道与 R 脚本进行输入输出交互，执行 R UDF。
*   **`RBackend` / `RBackendHandler`**: 类似于 Py4J 服务器，它实现了一个基于 Netty 的 RPC 服务器，允许 R 客户端向 JVM 发送命令和调用 Java/Scala 对象。
*   **`RRDD`**: 封装在 Executor 上调用 R 进程进行计算的 RDD。
