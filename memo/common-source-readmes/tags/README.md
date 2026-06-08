# Tags 模块

`tags` 模块是 Apache Spark 的公共 API 标注（Annotations）定义模块，为 Spark 的接口和实现定义了稳定性等级和兼容性策略。

## 主要功能
- **稳定性等级定义**: 通过注解（如 `@Stable`, `@Evolving`, `@Experimental`, `@Unstable`）向用户表明 API 的成熟度和稳定性承诺。
- **可见性级别**: 通过 `@Private`, `@DeveloperApi`, `@ClassicOnly` 等注解控制代码的可见性和访问范围。
- **生命周期管理**: 帮助 Spark 追踪哪些 API 正在从公共 API 中移除或已弃用。

## 关键注解
- `@Evolving`: 表示 API 是公开的，但正在发展中，未来可能发生变化。
- `@Stable`: 表示 API 已成熟且稳定，不会轻易变化。
- `@Experimental`: 表示 API 正在试验中，不受标准稳定性策略约束。
- `@Unstable`: 表示 API 由于各种原因（如依赖不稳定第三方）存在风险。
- `@Private`: 标记为内部实现细节，不应被外部用户依赖。
- `@DeveloperApi`: 标记为开发者 API，面向高级用户，可能随时变更。
- `@AlphaComponent`: 标记为 Alpha 级别的组件，不推荐在实际生产环境使用。

## 目录结构
该模块主要位于 `org.apache.spark.annotation` 包下，包含 Java 注解定义和 Scala 的包对象定义。