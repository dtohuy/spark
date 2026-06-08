Apache Spark 项目目录结构详解

这是一个递归的项目结构指南，帮助你理解 Spark 的各个组成部分。Spark
项目非常庞大，包含核心引擎、SQL 引擎、机器学习库、多语言支持以及大量的连接器。

1. 核心模块 (Java/Scala)

这些目录包含了 Spark 的主要功能实现，是性能优化和架构设计的核心。

- core/ (心脏)
    - 描述: Spark 的核心引擎。包含了 RDD 抽象、任务调度 (DAGScheduler,
      TaskScheduler)、Shuffle 管理、序列化器和内存管理。
    - 关键文件: SparkContext.scala (入口), rdd/*.scala (RDD 实现),
      scheduler/*.scala (调度逻辑).
- sql/ (结构化数据处理)
    - 描述: Spark SQL 引擎，包含强大的 Catalyst 优化器。
    - 子目录:
        - catalyst/: Catalyst 优化器核心。包含 SQL
          解析、逻辑计划优化和物理计划生成 (Optimizer, Analyzer).
        - core/: DataFrame/Dataset API。执行物理计划（如 Tungsten 代码生成）。
        - hive/: Hive 兼容性。实现 Hive Metastore 和 SerDe 的支持。
        - connect/: Spark Connect。全新的客户端-服务器架构，允许通过 gRPC 远程连接
          Spark。
        - api/: SQL 类型系统 (Spark SQL types).
- mllib/ (机器学习)
    - 描述: 分布式机器学习库。包含分类、回归、聚类、协同过滤等算法。
    - 关键目录: ml/feature (特征工程), ml/classification (分类).
- mllib-local/ (本地机器学习)
    - 描述: 运行在单机上的 ML 算法，用于不需要分布式计算的场景。
- streaming/ (流处理 - Legacy)
    - 描述: 旧版 DStream API (Discretized Stream)。虽然已过时，但其设计理念是
      Structured Streaming 的前身。
- graphx/ (图计算)
    - 描述: 分布式图计算引擎，实现了 Pregel API。

2. 语言支持与 REPL

- python/ (PySpark)
    - 描述: Python API 绑定。通过 Py4J 与 JVM 通信。
    - 关键目录:
        - pyspark/core: Python 层面的 SparkContext.
        - pyspark/sql: DataFrame, SparkSession 的 Python 实现。
        - pyspark/pandas: PySpark Pandas API (Koalas) 的实现。
        - pyspark/ml: Python 机器学习管道。
- R/ (SparkR)
    - 描述: R 语言的 Spark 接口。
- repl/ (交互式解释器)
    - 描述: Spark Shell 和 Scala REPL 的实现。

3. 通用基础设施 (common/)

这些是被多个核心模块共用的底层库，是理解 Spark 性能优化的关键。

- kvstore/ (Key-Value 存储)
    - 描述: 基于 RocksDB 或内存的键值对存储，用于 Spark History Server
      加速元数据读取。
- network-common/ (网络框架)
    - 描述: 基于 Netty 的底层网络通信层。
- network-shuffle/ (Shuffle 服务)
    - 描述: External Shuffle Service 的实现，允许 Executor 之间高效地拉取
      Shuffle 数据。
- network-yarn/ (YARN 网络集成)
    - 描述: 针对 YARN 环境的网络安全配置。
- unsafe/ (Unsafe 内存操作)
    - 描述: 使用 sun.misc.Unsafe 实现堆外内存管理，避免 JVM GC 的开销。
- sketch/ (概率算法)
    - 描述: 概率数据结构和算法，如 Count-Min Sketch 和 HyperLogLog。
- tags/ (应用标记)
    - 描述: 用于追踪和监控 Spark 应用的元数据框架。
- variant/ (SQL Variant)
    - 描述: 支持半结构化数据的 Variant 类型。
- utils/ & utils-java/
    - 描述: 通用的工具类。

4. 生态连接器 (connector/)

- kafka-0-10/ (Kafka 集成)
    - 描述: Source 和 Sink 连接器，支持从 Kafka 读写数据。
- avro/ (Avro 序列化)
    - 描述: Avro 格式的读写支持。
- protobuf/ (Protobuf 序列化)
    - 描述: Google Protocol Buffers 的支持。
- docker-integration-tests/ (集成测试)
    - 描述: 用于测试各种数据库/服务集成的 Docker 测试套件。

5. 资源管理 (resource-managers/)

- yarn/ (YARN 集群管理)
    - 描述: Spark on YARN 的实现，包括 ApplicationMaster 和 Container 逻辑。
- kubernetes/ (K8s 集群管理)
    - 描述: Spark on Kubernetes 的实现，包括 Driver 和 Executor 的 Pod 管理。

6. 云集成

- hadoop-cloud/
    - 描述: 针对特定云存储平台（如 S3、GCS、Azure Blob
      Storage）的优化和连接器实现。

7. 工具与构建系统

- launcher/ (启动器)
    - 描述: Java API，用于以编程方式启动 Spark 应用。
- project/
    - 描述: Maven 项目配置 (pom.xml 的模块定义)。
- build/
    - 描述: SBT 构建逻辑。
- tools/
    - 描述: 代码生成和辅助工具。

8. 运维与管理脚本

- bin/ (可执行脚本)
    - 描述: 用户命令入口，如 spark-submit, pyspark, spark-shell。
- sbin/ (集群管理脚本)
    - 描述: 运维命令，如 start-master.sh, start-worker.sh, stop-cluster.sh。
- conf/ (配置模板)
    - 描述: 配置文件目录，包含 log4j2.properties, spark-defaults.conf 的示例。

9. 文档与数据

- docs/ (项目文档)
    - 描述: Jekyll 格式的官方文档源码。
- data/ (示例数据)
    - 描述: 运行测试和官方示例所需的示例数据（如 kmeans_data.txt, ML 图片）。
- examples/ (官方示例)
    - 描述: 包含 Scala, Java, Python, SQL, R 的示例代码。

10. 开发辅助

- dev/ (开发工具)
    - 描述: Release 脚本、代码格式化检查 (lint)、CI 镜像生成器。
- ui-test/ (UI 测试)
    - 描述: 用于测试 Spark Web UI 的集成测试。