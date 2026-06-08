# 存储 UI (Storage UI)

此目录包含了 Spark Web UI 中关于存储（Storage）信息的页面实现，用于展示 RDD 缓存和内存使用情况。

## 关键类 (Key Classes)

*   **`StorageTab`**: UI 中的 "Storage" 标签页。
*   **`StoragePage`**: 显示当前被缓存的（Persisted/Cached）所有 RDD 及其占用内存和磁盘空间的列表。
*   **`RDDPage`**: 显示某个特定缓存 RDD 的详细信息，包括其各个分区（Partitions）分布在哪些 Executor 上以及它们的具体大小。
