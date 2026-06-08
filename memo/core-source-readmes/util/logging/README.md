# 日志工具 (Logging Utilities)

此目录包含特定于 Spark 执行上下文的日志记录和文件追加工具。

## 关键类 (Key Classes)

*   **`FileAppender` / `RollingFileAppender`**: 用于将 Executor 或 Driver 进程的标准输出（stdout）和标准错误（stderr）连续写入并重定向到本地文件系统中的类，并支持基于大小或时间的日志文件滚动策略，防止日志文件无限增长填满磁盘。
*   **`DriverLogger`**: 用于将 Driver 端的特定日志持久化到分布式文件系统（如 HDFS），供后续在 History Server 中查看。
