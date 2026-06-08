# internal

**用途 (Purpose)**:
包含 Spark 内部使用的配置、日志记录、插件和其他不作为公共 API 暴露的核心实用工具。

**主要文件/类 (Key Files/Classes)**:
- `config/`: 包含各种内部配置参数的定义（如 `ConfigBuilder`）。
- `Logging.scala`: Spark 内部统一的日志特性 (Trait)。
- `plugin/`: 支持 Spark 内部插件系统的代码。
