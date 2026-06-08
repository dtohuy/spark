# rpc

**用途 (Purpose)**:
定义 Spark 组件（如 Driver, Executor, Master, Worker）之间相互通信的远程过程调用 (RPC) 框架的抽象层。

**主要文件/类 (Key Files/Classes)**:
- `RpcEndpoint.scala` / `RpcEndpointRef.scala`: RPC 端点及其引用的抽象定义。
- `RpcEnv.scala`: RPC 环境，负责消息的路由。
- 底层通常由 Netty (netty-rpc) 实现。
