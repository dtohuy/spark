# 历史服务器 (History Server)

此目录包含 Spark History Server 的实现。历史服务器用于读取 Spark 应用程序写入的事件日志（Event Logs），并在 Web UI 上重建已完成的应用程序的状态，方便事后监控和调试。

## 关键类 (Key Classes)

*   **`HistoryServer`**: 历史服务器的主入口类。它启动一个 Web 服务器并定期检查配置的日志目录中的新应用程序日志。
*   **`FsHistoryProvider`**: 基于文件系统的日志提供者。它解析 HDFS 或本地文件系统上的事件日志文件，并将解析后的应用程序运行状态存储在内存或 LevelDB/RocksDB 中，供 UI 层查询。
*   **`EventLogFileReaders` / `EventLogFileWriters`**: 用于读取和写入不同格式和版本的事件日志文件的工具类（例如，支持日志滚动）。
