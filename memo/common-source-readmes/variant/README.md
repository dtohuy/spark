# Variant 模块

`variant` 模块提供了 Apache Spark 针对半结构化数据（如 JSON）的 `Variant` 类型的 Java 原生实现。

## 主要功能
- **灵活的数据存储**: `Variant` 结构提供了一种对非强 schema 的半结构化数据的自描述存储方式，通过区分 "Value"（数据实体）和 "Metadata"（如字典键、类型信息）来避免数据的冗余存储。
- **动态解析与转换**: 将 JSON 或类似的格式解析为原生的二进制 Variant 表示，并支持在 Variant 与 JSON 字符串之间互相转换（`VariantBuilder`, `Variant#toJson`）。
- **Shredding（分解）机制**: `VariantShreddingWriter` 提供了一种将 Variant 的一部分数据抽取（Shredding）到对应的物理列中的能力，保留不能推断为明确类型的部分作为剩余 Variant，这对列存和快速查询至关重要。

## 关键类
- `Variant`: 表示一个 Variant 值的封装，包含底层二进制数据和解析方法（结构上等价于内部的 `VariantVal`，独立模块是为了不直接依赖 Spark SQL 的复杂执行树）。
- `VariantBuilder`: 核心构建器，能够将 JSON 等数据逐字段解析并写入连续的、符合 Variant 二进制格式的字节数组中。
- `VariantUtil`: 定义了 Variant 二进制协议规范的常量和工具方法。
- `VariantShreddingWriter`: 支持将 JSON 树结构打散为具名列的操作。

## 目录结构
主要实现在 `org.apache.spark.types.variant` 包下。