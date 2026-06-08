# storage

**用途 (Purpose)**:
管理缓存的 RDD 数据流、Shuffle 数据和广播变量的数据块 (Blocks)。负责在内存、本地磁盘或堆外内存中存储数据，并提供元数据跟踪。

**主要文件/类 (Key Files/Classes)**:
- `BlockManager.scala`: 运行在每个节点上，负责实际物理存储和提取数据块。
- `BlockManagerMaster.scala`: 在 Driver 端跟踪所有节点的 BlockManager 的元数据。
- `DiskStore.scala` / `MemoryStore.scala`: 负责在本地磁盘或内存中存储数据块的具体实现。
