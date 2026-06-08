# Spark Connector 模块详解

本节将深入分析 `connector/` 目录下各个数据源连接器的核心功能与实现。连接器允许 Spark 读取或写入不同格式的外部存储和消息系统。

## 1. `kafka-0-10`, `kafka-0-10-sql`, `kafka-0-10-token-provider` (Kafka 集成)

**功能概述**：提供与 Apache Kafka (版本 >= 0.10.x) 的深度集成支持。包括流式写入、结构化流支持以及安全认证集成。

**关键子模块**：
- **`kafka-0-10/`**：DStream 和核心 Kafka 连接器，支持偏移量管理、消费者拉取以及 DStream 生成。
- **`kafka-0-10-sql/`**：为 Structured Streaming 提供 DataFrame 支持。
  - **关键类**：`KafkaSourceProvider`, `KafkaRelation`，使你可以通过 `spark.readStream.format("kafka")` 读取数据。
- **`kafka-0-10-token-provider/`**：处理 Kafka 的安全认证机制（如 SASL/Kerberos），提供认证 Token 以在安全的 Kafka 集群中操作。

## 2. `avro` (Avro 格式解析)

**功能概述**：提供对 Apache Avro 数据格式的读写支持。Avro 是一种基于模式 (Schema) 的紧凑型二进制序列化格式，在 Hadoop 生态圈中广泛使用。

**关键类与文件**：
- 提供 DataSource V2 接口 (`spark.read.format("avro")`)。
- `AvroDataToCatalyst` / `CatalystDataToAvro`：处理 Catalyst (Spark SQL 的内部数据结构) 与 Avro Schema 之间的互转。

## 3. `protobuf` (Protocol Buffers 解析)

**功能概述**：支持读取和写入 Protocol Buffers (Protobuf) 序列化数据，通常用于与后端系统通信及处理高性能序列化格式的数据。

**关键功能**：
- 支持 `from_protobuf` 和 `to_protobuf` 内置函数。
- 解析 Protobuf 描述符以匹配 DataFrame 模式。

## 4. `kinesis-asl` (Amazon Kinesis 集成)

**功能概述**：Amazon Kinesis 的连接器，支持 DStream 处理流数据（Kinesis 是一种云端实时数据流服务）。

**关键类与文件**：
- 使用 AWS SDK (Kinesis Client Library, KCL) 处理 Shard 生命周期。
- 提供 `KinesisUtils` 创建输入 DStream。

## 5. `docker-integration-tests` 与 `profiler`

- **`docker-integration-tests/`**：基于 Docker 容器的集成测试框架，用来测试包含外部系统依赖的模块（如在独立的 MySQL/Postgres 容器中测试 JDBC 源）。
- **`profiler/`**：提供 Spark 应用层面的性能剖析工具（与 JVM 层面的 profiler 有别）。

## 6. `spark-ganglia-lgpl`

**功能概述**：Ganglia 是一个经典的可扩展集群监控系统。该模块提供了将 Spark 的 Metrics 推送到 Ganglia 的 Sink 实现。

**备注**：因包含 LGPL 协议的依赖项，故将其分离，保持核心包遵守 Apache 2.0 协议。