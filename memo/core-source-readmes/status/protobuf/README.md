# 状态 Protobuf 序列化 (Status Protobuf Serialization)

此目录包含了利用 Protocol Buffers 对 Spark 的 UI 和监控状态数据（如 Job, Stage, Task 信息）进行序列化和反序列化的类。这主要用于在 History Server 的底层存储引擎（如 LevelDB/RocksDB）中高效地持久化和读取状态数据。

## 关键类 (Key Classes)

*   **各种 `*Serializer` 类 (如 `JobDataWrapperSerializer`, `TaskDataWrapperSerializer`)**: 这些类负责将监控系统中的包装器类（如 `JobDataWrapper`）转换为 Protobuf 消息字节流，反之亦然。这种基于 Protobuf 的存储方式相比 Java 原生序列化大幅度减少了存储空间，并提高了历史服务器的加载速度。
*   **`ProtobufSerDe`**: 统一管理各个序列化器的注册和调用。
