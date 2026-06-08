# shuffle

**用途 (Purpose)**:
管理 Shuffle 操作的生命周期（Map 阶段的写入和 Reduce 阶段的读取）。Shuffle 是 Spark 中成本最高的操作之一，包内实现专注于高效的 I/O 和内存使用。

**主要文件/类 (Key Files/Classes)**:
- `ShuffleManager.scala`: 整个 Shuffle 系统的管理接口（目前主要是 SortShuffleManager）。
- `BlockStoreShuffleReader.scala`: Reduce 任务从网络或本地磁盘读取 Map 输出数据的阅读器。
- `IndexShuffleBlockResolver.scala`: 基于索引的 Shuffle 数据块解析器，维护 Map 输出的索引文件。
