# REST 提交服务器 (REST Submission Server)

此目录包含了使用 REST API 协议向 Spark 集群（主要是 Standalone 和 Mesos 模式）提交应用程序的实现。这允许非 Java 客户端或脚本通过 HTTP 请求轻松地启动 Spark 作业。

## 关键类 (Key Classes)

*   **`StandaloneRestServer` / `RestSubmissionServer`**: 运行在 Master 节点上的嵌入式 HTTP 服务器，接收来自客户端的 REST 提交请求（如 `CreateSubmissionRequest`），并在集群中启动相应的 Driver。
*   **`RestSubmissionClient`**: REST 客户端实现，通过发送 HTTP 请求（如 POST）来提交或查询应用程序状态，供 `spark-submit` 脚本在内部使用。
*   **`SubmitRestProtocolMessage` (及其子类)**: 定义了 REST API 请求和响应的 JSON 数据结构。
