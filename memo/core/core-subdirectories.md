# Spark Core Subdirectories Index

This document provides an index of the key subdirectories within `spark/core/src/main/scala/org/apache/spark/`, outlining their primary responsibilities and important components.

| Directory | Purpose | Key Components |
| :--- | :--- | :--- |
| `api` | 提供与其他语言(Java, Python, R)的互操作 API。 | `JavaSparkContext`, Python/R 通信相关代码 |
| `broadcast` | 实现广播变量，允许在集群中高效分发只读数据。 | `TorrentBroadcast`, `BroadcastManager` |
| `deploy` | 包含不同资源管理器(Standalone, YARN 等)的集群部署和应用提交流程。 | `SparkSubmit`, Standalone Master/Worker, `Client` |
| `errors` | 集中管理和定义 Spark Core 的错误类型和异常信息。 | `SparkCoreErrors` |
| `executor` | 包含在 Worker 上运行的 Executor 的核心逻辑，负责执行 Task。 | `Executor`, `CoarseGrainedExecutorBackend` |
| `input` | 提供读取特定 Hadoop 输入格式（如自定义二进制或全文本格式）的类。 | `WholeTextFileInputFormat`, `PortableDataStream` |
| `internal` | 包含 Spark 内部的配置、日志接口及内部使用的插件工具。 | `config` 包, `Logging` Trait |
| `io` | 处理底层的 I/O 流和数据压缩机制(LZ4, Snappy 等)。 | `CompressionCodec` |
| `launcher` | 提供通过代码以编程方式启动 Spark 应用程序的后端实现。 | `LauncherBackend`, 参数解析器 |
| `mapred` | 包含为了兼容较老的 Hadoop MapReduce API 而存在的代码。 | `SparkHadoopMapRedUtil` |
| `memory` | 动态管理执行(Execution)与存储(Storage)内存之间的分配。 | `UnifiedMemoryManager`, `ExecutionMemoryPool` |
| `metrics` | 实现用于将各类监控指标导出到多种系统(JMX, Graphite等)的度量系统。 | `MetricsSystem`, 各类 sinks 和 sources |
| `network` | 负责基于 Netty 的网络数据传输和 Shuffle 数据的获取。 | `BlockTransferService`, `BlockDataManager` |
| `partial` | 支持近似估算与边界计算算法，用于例如 `countApprox` 操作。 | `ApproximateEvaluator`, `BoundedDouble` |
| `paths` | 包含解析与处理特定文件系统 URI 的辅助工具类。 | `SparkPath` |
| `rdd` | 包含 Spark 核心抽象的各种弹性分布式数据集(RDD)的具体实现类。 | `BlockRDD`, `CheckpointRDD`, `ShuffledRDD` 等 |
| `resource` | 负责管理额外调度资源(如 GPU, FPGA)的发现、分配与跟踪。 | `ResourceAllocator`, 资源发现插件 |
| `rpc` | 定义节点（Driver, Executor, Master等）间通信的 RPC 框架抽象层。 | `RpcEndpoint`, `RpcEnv` |
| `scheduler` | Spark的核心调度引擎，负责DAG构建、Stage划分和Task在集群的分配与容错。| `DAGScheduler`, `TaskScheduler`, `TaskSetManager` |
| `security` | 处理访问控制、数据加解密支持以及基于 Hadoop 的安全凭证管理。 | `CryptoStreamUtils`, 授权 token providers |
| `serializer` | 提供数据的序列化与反序列化框架，支持网络传输与磁盘持久化。 | `KryoSerializer`, `JavaSerializer` |
| `shuffle` | 实现并管理核心的 Shuffle 操作，负责 Map 端数据的写入和 Reduce 端的提取。 | `ShuffleManager`, `BlockStoreShuffleReader` |
| `status` | 记录应用程序实时或历史状态的数据持久化与状态更新系统，用于支持UI展示。 | `AppStatusStore`, `AppStatusListener` |
| `storage` | 管理数据的物理存储（内存/磁盘），处理缓存RDD、Shuffle 块的元数据。 | `BlockManager`, `MemoryStore`, `DiskStore` |
| `ui` | 包含基于 Web 接口展示运行状态信息的各类选项卡页面逻辑。 | `SparkUI`, `ConsoleProgressBar` |
| `util` | 包含系统工具、集合类、并发方法和累加器(Accumulators)等全局共享代码。 | `Utils`, `AccumulatorV2`, `ThreadUtils` |

*For detailed explanations of each directory, refer to the `README.md` file located inside the respective source directory.*
