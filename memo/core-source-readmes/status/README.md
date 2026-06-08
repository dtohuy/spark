# status

**用途 (Purpose)**:
收集和存储正在运行或已完成的 Spark 应用的状态数据。支持实时 Spark UI 和 History Server 的数据后端。使用 KVStore (LevelDB/RocksDB) 提供高效的状态查询。

**主要文件/类 (Key Files/Classes)**:
- `AppStatusListener.scala`: 监听来自总线的事件 (SparkListenerEvents) 并更新状态存储。
- `AppStatusStore.scala`: 提供读取应用当前运行状态的 API。
- `AppHistoryServerPlugin.scala`: 用于为 History Server 提供持久化日志数据解析的插件接口。
