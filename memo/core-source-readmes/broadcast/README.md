# broadcast

**用途 (Purpose)**:
实现 Spark 的广播变量 (Broadcast Variables) 功能。广播变量允许开发人员在集群的每台机器上缓存一个只读变量，而不是将其副本传递给任务。这对于提供大型输入数据集的副本或配置信息非常有用。

**主要文件/类 (Key Files/Classes)**:
- `Broadcast.scala`: 广播变量的抽象基类。
- `BroadcastManager.scala`: 管理广播变量的生命周期。
- `TorrentBroadcast.scala`: 默认的广播实现，使用类似 BitTorrent 的协议在 Executor 之间高效地分发数据。
