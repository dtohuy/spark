# 内存存储 (Memory Storage)

此目录包含 Spark 在内存中存储块数据（Block Data）的底层实现。它负责管理执行器（Executor）内存中的数据块（如 RDD 缓存数据、广播变量）。

## 关键类 (Key Classes)

*   **`MemoryStore`**: Spark 内存存储系统的核心类。它负责在 Java 堆内存和堆外内存中存储以对象形式（反序列化）或字节缓冲区形式（序列化）存在的 Block。它与 `MemoryManager` 交互，以确保块存储不会超过可用内存限制。如果内存不足，它可能无法存储新的数据块，并向更上层的 `BlockManager` 报告。
