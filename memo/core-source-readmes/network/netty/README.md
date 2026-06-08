# Netty 网络通信 (Netty Network Communication)

此目录包含了 Spark 基于 Netty 实现的高性能网络通信组件，主要用于在不同节点之间传输大型块数据（如 Shuffle 数据、广播变量块）。

## 关键类 (Key Classes)

*   **`NettyBlockTransferService`**: 使用 Netty 实现的 `BlockTransferService`。它负责处理从远程节点获取 Block 的请求（Fetch Blocks）以及上传 Block 到远程节点的操作。
*   **`NettyBlockRpcServer`**: Netty RPC 服务器端处理程序，专门处理与 Block 传输相关的 RPC 请求，例如打开远程文件（用于 Shuffle）或者接收上传的 Block。
*   **`SparkTransportConf`**: 用于配置底层 Netty 传输层的实用工具类。
