# Apache Spark 源码目录全景图

这是一个递归生成的系列文档，帮助你系统化地理解 Apache Spark 的项目结构。所有文档均位于 `memo/` 目录下。

## 核心模块 (Core Modules)

### 1. Core 模块 (`memo/core/`)
*   **核心职责**: Spark 的心脏，提供基础的分布式计算引擎、内存管理、任务调度和存储抽象。
*   **入门文档**: `core/core.md` (组件概览)
*   **详细拆解**: `core/core-details.md` (rdd, scheduler, storage, memory, shuffle, executor 等子目录详解)
*   **核心类**: `SparkContext`, `RDD`, `DAGScheduler`, `TaskScheduler`, `BlockManager`, `MemoryManager`

### 2. SQL 模块 (`memo/sql/`)
*   **核心职责**: Spark 的结构化数据处理引擎，包含强大的 Catalyst 优化器。
*   **入门文档**: `sql/sql.md` (Catalyst Pipeline 流程)
*   **详细拆解**: `sql/sql-details.md` (catalyst, core, hive, connect, api 子目录详解)
*   **核心概念**: 解析 (Parsing) -> 分析 (Analysis) -> 优化 (Optimization) -> 物理计划 (Physical Planning) -> 钨丝计划 (Tungsten)

## 机器学习 (Machine Learning)

### 3. MLlib 模块 (`memo/mllib/`)
*   **核心职责**: 分布式机器学习库。
*   **入门文档**: `mllib/mllib.md` (Pipeline 机制)
*   **详细拆解**: `mllib/mllib-details.md` (ml, mllib, classification, clustering, tuning 子目录详解)
*   **核心概念**: `Transformer`, `Estimator`, `Pipeline`, `Model`

## 语言支持 (Language Support)

### 4. PySpark 模块 (`memo/python/`)
*   **核心职责**: Python API 绑定，通过 Py4J 与 JVM 通信。
*   **入门文档**: `python/python.md` (Python-JVM 交互架构)
*   **详细拆解**: `python/python-details.md` (pyspark/core, sql, ml, pandas, streaming 子目录详解)

### 5. 通用基础设施 (`memo/common/`)
*   **核心职责**: 被多个核心模块共用的底层库。
*   **入门文档**: `common/common.md` (基础设施概览)
*   **详细拆解**: `common/common-details.md` (kvstore, network-common, unsafe, sketch, variant 子目录详解)

## 生态集成 (Ecosystem Integration)

### 6. 连接器 (`memo/connector/`)
*   **核心职责**: 内置数据源连接器。
*   **入门文档**: `connector/connector.md`
*   **详细拆解**: `connector/connector-details.md` (kafka, avro, protobuf, kinesis 子目录详解)

### 7. 资源管理器 (`memo/resource-managers/`)
*   **核心职责**: 抽象集群资源管理层，支持 YARN 和 Kubernetes。
*   **入门文档**: `resource-managers/resource-managers.md`
*   **详细拆解**: `resource-managers/resource-managers-details.md` (yarn, kubernetes 子目录详解)

### 8. 云集成 (`memo/cloud/`)
*   **核心职责**: 针对 S3、GCS 等云存储的优化。
*   **入门文档**: `cloud/cloud.md`
*   **详细拆解**: `cloud/cloud-details.md` (PathOutputCommitProtocol, 对象存储集成)

## 工具与运维 (Tools & Ops)

### 9. 工具 (`memo/tools/`)
*   **核心职责**: 代码生成、构建工具和交互式解释器。
*   **文档路径**: `tools/tools.md`
*   **核心内容**: `SparkLauncher`, `spark-shell`, `examples`

### 10. 运维 (`memo/ops/`)
*   **核心职责**: 运维脚本和集群管理指南。
*   **文档路径**: `ops/README.md`
*   **核心内容**: `bin/`, `sbin/`, `conf/` 目录功能解析。

## 学习路径建议

1.  **入门**: 从 `memo/core/core.md` 和 `memo/sql/sql.md` 开始，理解 Spark 的基础抽象和查询流程。
2.  **深入**: 查看 `memo/core/core-details.md` 和 `memo/sql/sql-details.md`，追踪具体的实现逻辑。
3.  **扩展**: 探索 `memo/common/common-details.md` (性能优化基础) 和 `memo/connector/connector-details.md` (数据集成)。
## 流处理与图计算 (Streaming & Graph)

### 11. Streaming 模块 (`memo/streaming/`)
*   **核心职责**: 传统的基于微批处理的流计算引擎 (DStream API)。
*   **详细拆解**: `streaming/streaming-details.md`
*   **核心概念**: `DStream` (离散化流), `Receiver` (接收器), Checkpoint 容错机制。

### 12. GraphX 模块 (`memo/graphx/`)
*   **核心职责**: 分布式图计算引擎。
*   **详细拆解**: `graphx/graphx-details.md`
*   **核心概念**: `VertexRDD`, `EdgeRDD`, `EdgeTriplet`, `Pregel` API 模型。

## Python 与外部集成 (Python & Integrations)

### 13. PySpark 模块 (`memo/python-source-readmes/`)
*   **核心职责**: Spark 的 Python 语言绑定实现。
*   **架构描述**: 涵盖 `core` (与 JVM 交互的上下文和 RDD), `sql` (DataFrame API 及 Catalyst 代理), `pandas` (Pandas API on Spark), 以及 `ml` (机器学习模块)。

### 14. 资源管理器模块 (`memo/resource-managers-source-readmes/`)
*   **核心职责**: 适配不同集群调度框架的资源分配与部署机制。
*   **架构描述**: 涵盖 `yarn` (Spark on YARN 的 ApplicationMaster 与调度器实现) 和 `kubernetes` (Spark on K8s 的原生驱动器与执行器 Pod 生命周期管理)。

### 15. 连接器模块 (`memo/connector-source-readmes/`)
*   **核心职责**: 官方提供的数据源集成实现。
*   **架构描述**: 涵盖 `kafka-0-10` (Direct DStream 及 Structured Streaming 结构化集成), `avro` (复杂嵌套数据类型的序列化支持), `protobuf` (基于 proto schema 的读写转换) 以及流处理相关的 `kinesis-asl` 集成。
