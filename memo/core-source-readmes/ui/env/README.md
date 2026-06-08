# 环境 UI (Environment UI)

此目录包含了 Spark Web UI 中用于展示应用程序运行环境配置信息的页面实现。

## 关键类 (Key Classes)

*   **`EnvironmentPage`**: 渲染 "Environment" 标签页的类。它以表格形式展示 Spark 运行时的各类配置属性（如 Spark Properties, 系统属性, Classpath, 用户自定义配置），对于排查配置问题非常有用。
