# 集合工具箱 (Collection Utilities)

此目录包含了一系列高度优化的集合数据结构和内存管理工具。这些专门定制的集合旨在降低对象创建开销、减少垃圾回收（GC）压力，并在处理大量数据时提供高性能，是 Spark 高效运行的基石。

## 关键类 (Key Classes)

*   **`AppendOnlyMap`**: 一个基于开放地址哈希表的高效 Map，只支持插入和更新操作。它在处理如 GroupBy 等操作时非常高效。
*   **`ExternalAppendOnlyMap`**: 扩展了 `AppendOnlyMap`，当内存中的数据增长超过阈值时，能够将数据溢写（spill）到磁盘并在最后进行归并，用于处理内存放不下的大规模聚合操作。
*   **`ExternalSorter`**: 用于在 Shuffle 和其他需要排序的场景中，对数据进行内存内排序，并在内存不足时溢写到磁盘的外部排序器。
*   **`OpenHashSet` / `OpenHashMap`**: 基于基本类型和对象的高性能哈希集合/映射，避免了 Java 标准库中自动装箱（boxing）带来的开销。
*   **`BitSet` / `CompactBuffer`**: 其他为了特定场景优化内存占用的基本数据结构。
