# Utils 模块

`utils` 模块是 Apache Spark 的核心工具库，提供了一系列通用的 Scala 工具函数和类，涵盖了错误处理、系统配置、日志管理、集合操作、版本解析等基础能力，是 Spark 各个模块广泛依赖的基础设施。

## 主要功能
- **错误处理与日志**: 提供统一的异常处理框架（如 `SparkException`）、错误信息读取（`ErrorClassesJSONReader`）和日志工具（`LogUtils`）。
- **系统工具**: 包含系统环境检测（`SparkSystemUtils`）、版本解析（`VersionUtils`）和运行时环境获取（`SparkEnvUtils`）。
- **集合与数据结构**: 提供了丰富的集合扩展（`SparkCollectionUtils`）和隐式转换（`ArrayImplicits`）。
- **配置管理**: 字符串替换（`StringSubstitutor`）和环境变量、配置键的解析工具。
- **JSON 处理**: 提供便捷的 JSON 操作函数（`JsonUtils`）。

## 关键类和子包
- `org.apache.spark`: 根级工具。
    - `SparkException`: Spark 通用异常。
    - `SparkBuildInfo`: 构建信息（如 Scala 版本、Hadoop 版本）获取。
- `org.apache.spark.util`: 通用工具包。
    - `SparkFileUtils`: 文件操作的工具类。
    - `VersionUtils`: Spark 版本解析。
    - `LogUtils`: 日志管理辅助工具。

## 目录结构
该模块源码主要位于 `org.apache.spark` 和 `org.apache.spark.util` 包下。