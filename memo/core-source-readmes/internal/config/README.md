# 内部配置 (Internal Configuration)

此目录包含了 Spark 系统内部使用的强类型配置系统（Typed Configuration System）。它通过集中定义配置项，提供类型安全、默认值、弃用警告等功能，避免了硬编码的配置键字符串。

## 关键类 (Key Classes)

*   **`SparkConfigProvider`**: 抽象配置提供者。
*   **各个子对象 (如 `Network`, `UI`, `Kryo`, `Python`)**: 按照模块将配置项分类。例如，`Network` 对象中定义了 `spark.network.timeout` 等所有网络相关的 `ConfigEntry`，提供了参数的名称、默认值和类型信息。
