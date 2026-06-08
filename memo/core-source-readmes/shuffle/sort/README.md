# 排序 Shuffle (Sort Shuffle)

此目录包含了 Spark 默认的基于排序的 Shuffle（Sort-Based Shuffle）机制的实现。这种 Shuffle 方式通过在 Mapper 端对数据进行排序和合并，从而显著减少了生成的中间文件数量和内存占用。

## 关键类 (Key Classes)

*   **`SortShuffleManager`**: 基于排序的 Shuffle 管理器，是 Spark 的默认 `ShuffleManager`。它负责根据依赖关系选择合适的 `ShuffleWriter`。
*   **`SortShuffleWriter`**: 核心的 Shuffle 写入器。它接收 Mapper 输出的记录，可能将它们写入一个内存缓冲区并在必要时溢写（spill）到磁盘上的临时文件中，最后将所有临时文件合并为一个数据文件和一个对应的索引文件，供 Reducer 读取。
