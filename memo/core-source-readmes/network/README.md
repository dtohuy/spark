# network

**用途 (Purpose)**:
负责处理节点之间的数据获取和传输，尤其是 Shuffle 数据的拉取 (Fetch) 和 RDD 块的传输。它构建在 `spark-network-common` 模块的 Netty 实现之上。

**主要文件/类 (Key Files/Classes)**:
- `BlockTransferService.scala`: 管理网络块传输的服务接口。
- `netty/NettyBlockTransferService.scala`: 基于 Netty 的具体网络传输服务实现。
- `BlockDataManager.scala`: 处理来自网络层的针对本地 Block 的读写请求。
