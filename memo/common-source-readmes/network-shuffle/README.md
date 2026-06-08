# Network Shuffle 模块

`network-shuffle` 模块是 Spark 外部 Shuffle 服务的核心实现，允许 Executor 从远程节点拉取 Shuffle 数据，而不依赖原始的 Map 输出位置。

## 主要功能
- **External Shuffle Service**: 提供了独立于 Spark Executor 的 Shuffle 数据获取服务。
- **高效的 Shuffle 数据获取**: 基于 `network-common` 的高效传输机制。
- **块管理**: 管理本地磁盘上的 Shuffle 文件，并提供元数据服务。

## 目录结构
该模块主要位于 `org.apache.spark.network.shuffle` 包下。