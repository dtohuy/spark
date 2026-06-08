# 内部插件系统 (Internal Plugin System)

此目录包含 Spark 内部的插件架构支持。Spark 允许用户通过实现插件接口来扩展 Spark 的功能（例如自定义指标收集），这些插件会在 Driver 和 Executor 的生命周期中被加载和初始化。

## 关键类 (Key Classes)

*   **`PluginContainer`**: 负责在 Spark 环境启动时加载和初始化用户配置的插件类。
*   **`PluginContextImpl`**: 实现了提供给插件的上下文环境（`PluginContext`），允许插件向 Spark 发送 RPC 消息或注册指标源。
