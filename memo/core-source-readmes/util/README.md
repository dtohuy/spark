# util

**用途 (Purpose)**:
提供在整个 Spark 代码库中使用的各种共享实用工具类，包括集合类、并发工具、系统工具、累加器等。

**主要文件/类 (Key Files/Classes)**:
- `Utils.scala` (顶层): 包含大量的静态实用函数（网络、系统、内存等）。
- `AccumulatorV2.scala`: 支持任务节点向 Driver 节点汇报聚合值的累加器 API。
- `ThreadUtils.scala`: 线程池和并发相关的实用方法。
- `collection/`: 自定义或优化的集合数据结构。
