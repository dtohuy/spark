# org.apache.spark.streaming

Spark Streaming 的核心实现目录。它提供了基于微批处理 (micro-batch) 的分布式流处理框架。

## 核心接口和类
- `StreamingContext`: Spark Streaming 功能的主要入口点，提供创建 DStream 的方法。
- `DStreamGraph`: 管理由 DStream 组成的依赖图。
- `Time` / `Duration` / `Interval`: 流处理中的时间管理抽象。
- `StreamingConf`: 流处理相关配置。

## 核心子包结构

*   [`dstream/`](dstream/README.md) - DStream 及其各种转换操作的实现。
*   [`receiver/`](receiver/README.md) - 数据接收器的框架抽象及实现。
*   [`scheduler/`](scheduler/README.md) - 批次调度器和作业生成。
*   [`api/`](api/README.md) - 特定语言或扩展 API，如 Java API 包装。
*   [`util/`](util/README.md) - 流处理工具类（如状态存储、定时器）。
*   [`checkpoint/`](checkpoint/README.md) - 元数据和数据容错的检查点机制实现（核心类散落在主目录中如 `Checkpoint.scala`）。
