# memory

**用途 (Purpose)**:
管理 Spark 应用程序的内存分配。它处理执行内存 (Execution Memory, 用于 Shuffle、Join、Sort) 和存储内存 (Storage Memory, 用于缓存 RDD 和广播变量) 之间的动态分配。

**主要文件/类 (Key Files/Classes)**:
- `MemoryManager.scala`: 内存管理器的抽象基类。
- `UnifiedMemoryManager.scala`: Spark 1.6+ 引入的默认统一内存管理器，允许执行内存和存储内存动态互相借用。
- `ExecutionMemoryPool.scala` / `StorageMemoryPool.scala`: 具体的内存池实现。
