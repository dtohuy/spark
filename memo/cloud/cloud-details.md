# Hadoop Cloud (云存储集成) 详解

本节将深入分析 `hadoop-cloud/` 目录下的云端存储连接与配置。Hadoop Cloud 并非独立的计算引擎，而是对 AWS S3、Azure Blob Storage、Google GCS 等对象存储服务的深度 Hadoop (HDFS API) 兼容性集成。

## 1. `hadoop-cloud` 的定位

在 Spark 架构中，`hadoop-cloud` 提供了一组针对云对象存储系统的预编译依赖和配置。它扩展了 Spark Core 的 `HadoopRDD` 和文件系统抽象能力，使其能直接操作云端数据湖。

**核心目标**：
- **高性能云数据访问**：利用对象存储的流式读写能力，避免不必要的数据本地化。
- **原生 URI 支持**：通过 `s3a://`, `wasb://`, `gs://` 等 URI 直接读写云端数据，而无需显式拷贝到 HDFS。
- **解耦计算与存储**：配合 Kubernetes 或 Yarn，实现真正的计算与存储分离。

## 2. 云存储集成策略

Spark 主要通过 Hadoop Common 的 `org.apache.hadoop.fs` 包来访问云存储。`hadoop-cloud` 模块的核心功能是通过 Maven 依赖引入各个云提供商的 Hadoop SDK 实现。

**支持的云存储方案**：
- **AWS S3**：通过 `hadoop-aws` 模块的 `s3a://` 协议。提供流式读写、文件分段上传及 AssumeRole 权限控制。
- **Microsoft Azure Blob Storage (WASB)**：通过 `hadoop-azure` 模块。
- **Google Cloud Storage (GCS)**：通过 `hadoop-gcs` 模块。

## 3. 关键实现细节 (代码路径：`hadoop-cloud/src/`)

虽然具体的 SDK 逻辑在外部依赖中，但 Spark 的 `hadoop-cloud` 目录通常包含：
- **`pom.xml`**：精确锁定各云厂商 Hadoop SDK 的版本，确保与 Hadoop 2.x/3.x 生态兼容。
- **配置模板**：提供针对高性能场景的 `core-site.xml` 配置示例（例如 S3 的缓冲区大小、推测执行关闭策略，因为对象存储的延迟与 HDFS 显著不同）。

## 4. 性能优化要点

在云环境下运行 Spark，数据倾斜和网络 I/O 是常见的性能瓶颈。`hadoop-cloud` 模块在设计上会强调以下几点：
1. **推测执行关闭**：对于 I/O 密集型任务，开启推测执行可能导致对象存储的额外写入开销。
2. **数据本地性**：在 Spark 调度时，由于计算节点与存储节点可能不在同一机房，Spark 的 Data Locality 优化策略需要特别调优。
3. **输出提交算法**：传统的 HDFS CommitProtocol 在云存储上可能存在最终一致性问题（例如 `fs.rename` 非原子性），Spark 提供了 `V1` 和 `V2` 提交算法来应对这些差异。

## 5. 总结

`hadoop-cloud` 是 Spark 拥抱多云战略的关键拼图。通过标准化的 Hadoop Filesystem 接口，开发者可以使用统一的 Spark API 操作存放在任何云平台上的数据，极大简化了多云数据湖架构的开发与运维复杂度。