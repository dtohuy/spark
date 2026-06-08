# 独立模式客户端 (Standalone App Client)

此目录包含与 Spark Standalone Master 进行通信的客户端逻辑，主要用于应用程序（Application）将自己注册到集群中。

## 关键类 (Key Classes)

*   **`StandaloneAppClient`**: 允许应用程序与 Standalone Master 通信的客户端接口。它负责向 Master 注册 Application，发送心跳，并请求 Executor 资源。
*   **`StandaloneAppClientListener`**: 回调接口，用于接收来自 Master 的异步事件通知，例如 Executor 添加或删除、注册成功、Master 断开连接等。
