# KVStore 模块

`kvstore` 模块是 Apache Spark 用于在本地存储应用程序数据的键值对（Key-Value）抽象层。

## 主要功能
- **统一的数据存储接口**: 提供 `KVStore` 接口，支持持久化（如 `RocksDB`）和内存（如 `InMemoryStore`）两种实现。
- **自动序列化与反序列化**: 使用 Jackson (基于 `KVStoreSerializer`) 处理对象转换，并支持自动压缩以节省磁盘空间。
- **索引管理**: 通过 `@KVIndex` 注解支持对特定字段建立索引，方便数据排序和高效查询，无需在应用层手动维护。
- **类型别名系统**: 在磁盘上使用简短的字节 ID 表示类型名，以减少存储空间。

## 关键类和接口
- `KVStore`: 核心接口，定义 `read`, `write`, `delete`, `view` 等操作。
- `RocksDB`: `KVStore` 的持久化实现，基于高性能的 RocksDB 数据库。
- `InMemoryStore`: `KVStore` 的内存实现，适用于测试或数据量较小的场景。
- `KVStoreSerializer`: 序列化器，默认使用 Jackson。
- `KVTypeInfo`, `RocksDBTypeInfo`: 负责解析和管理类型的元数据、索引信息。

## 目录结构
```java
org.apache.spark.util.kvstore/
├── KVStore.java           # 核心接口
├── KVStoreView.java       # 数据视图/迭代器工厂
├── KVStoreIterator.java   # 数据迭代器
├── KVIndex.java           # 索引注解
├── KVTypeInfo.java        # 类型元数据工具
├── RocksDB.java           # RocksDB 持久化实现
├── RocksDBTypeInfo.java   # RocksDB 类型解析
├── InMemoryStore.java     # 内存存储实现
└── ...其他工具类
```