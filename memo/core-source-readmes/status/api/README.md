# 状态 API (Status API)

此目录主要定义了用于暴露 Spark 应用程序运行状态的 RESTful API 接口的路由和处理逻辑。这些 API 提供 JSON 格式的作业和阶段级别的数据。

## 关键类 (Key Classes)

*   **`v1` 目录**: 包含了 API 的版本 1 实现，包括各类资源的端点。
    *   **`ApiRootResource`**: API 根路由管理器。
    *   **`ApplicationListResource` / `StagesResource` 等**: 具体的 JAX-RS 资源类，处理如 `/applications`, `/applications/{appId}/stages` 等 HTTP 请求，并将内部的监控数据转换为 JSON 响应。
