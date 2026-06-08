# Utils-Java 模块

`utils-java` 模块提供了一系列纯 Java 编写的基础工具类和接口，主要用于 Java API 的支持和底层的通用抽象，以避免由于 Scala 版本问题带来的兼容性负担。

## 主要功能
- **Java 函数接口**: 包含了大量为 Spark Java API 设计的函数式接口（在 `org.apache.spark.api.java.function` 包下），方便 Java 开发者使用 Lambda 表达式。
- **结构化日志**: 提供了基于 MDC（Mapped Diagnostic Context）的结构化日志工具（如 `SparkLogger`, `LogKeys`, `MDC`）。
- **通用工具集**: 提供了字节单位转换（`ByteUnit`）、Java 层面的基础辅助方法（`JavaUtils`）、简单的键值对容器（`Pair`）。
- **内存抽象**: 定义了内存访问模式（如 `MemoryMode`）。
- **查询上下文**: 定义了 SQL/DataFrame 等高级 API 中的错误位置和查询上下文 (`QueryContext`)。

## 关键类和子包
- `api.java.function/`: 定义了一系列 `Function` 接口，例如 `Function0`, `MapFunction`, `FlatMapFunction`, `FilterFunction` 等，这些接口主要被 Spark SQL 和 Dataset 的 Java API 广泛使用。
- `internal/`: 包含统一结构化日志门面的相关类，如 `SparkLogger` 和预定义的 `LogKeys`。
- `network.util/`: 包含与网络、字符串大小解析相关的工具，例如 `JavaUtils` 和 `ByteUnit`。
- `memory/`: 提供内存抽象。

## 目录结构
该模块的实现全部使用 Java。主要分布在 `org.apache.spark` 及其子包下。