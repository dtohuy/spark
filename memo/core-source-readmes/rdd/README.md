# rdd

**用途 (Purpose)**:
包含弹性分布式数据集 (Resilient Distributed Dataset, RDD) 的各种核心实现。RDD 是 Spark 中最基本的数据抽象，代表一个不可变、可分区的元素集合。

**主要文件/类 (Key Files/Classes)**:
- `RDD.scala` (通常在顶层，但在此包内有各种具体实现): 许多派生的 RDD 类在这里，如 `MapPartitionsRDD`, `ShuffledRDD`, `CoGroupedRDD`。
- `BlockRDD.scala`: 由 BlockManager 中存在的块构成的 RDD。
- `CheckpointRDD.scala`: 从 checkpoint 文件中恢复数据的 RDD。
