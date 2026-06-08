# Apache Spark 核心模块 (core) 子目录详解

## 目录结构
位于 `core/src/main/scala/org/apache/spark/`。

## 核心子目录与功能

### 1. rdd (弹性分布式数据集)
**功能：** Spark Core 的核心抽象，代表一个可并行操作的容错数据集。
**关键类/文件：**
- `RDD.scala`: 基类，定义了 transformation (map, filter) 和 action (reduce, collect)。
- `HadoopRDD.scala`: 支持读取 HDFS 或其他 Hadoop 兼容存储的数据。
- `ShuffledRDD.scala`: 代表 shuffle 操作后的数据分区。
- ` ParallelCollectionRDD.scala`: 在本地集合上创建 RDD 的实现。
- `CoGroupedRDD.scala`: 处理多个 RDD 的 co-group 操作。

### 2. scheduler (调度器)
**功能：** 负责将 DAG (有向无环图) 中的 RDD 运算拆解成 Task 并分配给 executors。
**关键类/文件：**
- `DAGScheduler.scala`: 高层调度器，根据宽依赖划分 stage，构建任务图。
- `TaskSchedulerImpl.scala`: 底层调度器，负责向集群资源管理器申请资源并将任务提交给 executor。
- `TaskSetManager.scala`: 管理一个 stage 内的一组 task 的生命周期。
- `ClusterManager.scala`: 抽象接口，用于与不同的集群管理器 (Standalone, Yarn, Mesos, K8s) 交互。
- `LiveListenerBus.scala`: 异步事件总线，用于传递应用运行事件给 UI。

### 3. storage (存储管理)
**功能：** 管理 Spark 应用在本地或集群中的块数据 (Block) 存储。
**关键类/文件：**
- `BlockManager.scala`: 核心组件，负责管理数据块的读写、存储级别和 disk store/memory store。
- `BlockManagerMaster.scala`: 在 Driver 端维护所有 Executor 的 block 元数据。
- `BlockManagerMasterEndpoint.scala`: Driver 端的通信端点。
- `MemoryStore.scala`: 管理驻留在内存中的 RDD 块和广播变量。
- `DiskStore.scala`: 管理驻留在磁盘上的数据块。

### 4. memory (内存管理)
**功能：** 管理 Execution (计算) 和 Storage (缓存) 之间的统一内存池。
**关键类/文件：**
- ` UnifiedMemoryManager.scala`: Spark 1.6+ 引入的统一内存管理模型，计算和存储共享内存。
- `MemoryManager.scala`: 抽象基类。
- `MemoryPool.scala`: 管理内存池的分配与回收。
- `MemoryConsumer.scala`: 任务或缓存申请内存的接口。

### 5. network (网络通信)
**功能：** 提供底层网络通信层，通常通过 `common/network-common` 实现，但在 core 中有相关集成和配置。
**关键类/文件：**
- `NettyUtils.scala`: 创建 Netty 事件循环组和 ByteBuf 分配器。
- `TransportRequestHandler.scala`: 处理来自远程 TransportClient 的请求。
- `TransportResponseHandler.scala`: 处理来自远程的响应。

### 6. shuffle (Shuffle 管理)
**功能：** 管理宽依赖 (如 groupByKey) 之间的数据重分区。
**关键类/文件：**
- `ShuffleManager.scala`: 抽象接口，屏蔽不同的 Shuffle 实现 (SortShuffle, HashShuffle)。
- `SortShuffleManager.scala`: 当前默认的 Shuffle 管理器。
- `ShuffleWriter.scala`: 将 map 任务结果写入磁盘。
- `ShuffleReader.scala`: 从 map 输出中读取数据。

### 7. 其他重要子目录

#### executor
**功能：** 在集群节点上运行任务的组件。
**关键类/文件：**
- `Executor.scala`: 执行器主类，运行任务线程并报告结果。
- `ExecutorExitCode.scala`: 定义执行器退出码。
- `ExecutorMetrics.scala`: 收集执行器级别的资源指标。

#### rpc (远程过程调用)
**功能：** Spark 内部组件间的高效通信。
**关键类/文件：**
- `RpcEndpoint.scala`: 通信端点接口。
- `RpcEnv.scala`: RPC 运行环境。
- `RpcEndpointRef.scala`: 远程端点的引用。

#### serializer (序列化)
**功能：** 数据序列化与反序列化。
**关键类/文件：**
- `Serializer.scala`: 序列化器接口。
- `JavaSerializer.scala`: 基于 Java 的序列化。
- `KryoSerializer.scala`: 高性能的 Kryo 序列化。

#### ui
**功能：** Spark Web UI 界面。
**关键类/文件：**
- `SparkUI.scala`: 主 UI 类。
- `SparkPlanGraph.scala`: 展示物理执行计划。
- `env` 包: 展示环境 (Environment) 标签页。

#### memory 与 storage 的紧密配合
Spark 的内存管理非常关键，`memory` 子目录下的类直接决定了 `storage` 中数据是否能完全缓存在内存中，以及 `scheduler` 中的计算是否能获得足够的内存来执行 `MapOutputTracker` 等关键组件。

#### broadcast (广播变量)
**功能：** 高效地将大数据集广播到每个节点。
**关键类/文件：**
- `BroadcastManager.scala`: 管理广播变量的生命周期。
- `TorrentBroadcast.scala`: 基于 BitTorrent 协议的广播实现，避免 Driver 单点瓶颈。

#### deploy (部署)
**功能：** 集群模式下的应用部署、Worker 管理和资源调度。
**关键类/文件：**
- `master`: Standalone Master 进程相关。
- `worker`: Standalone Worker 进程相关。
- `client`: 提交应用到集群的客户端工具。
- `SparkSubmit.scala`: 应用提交入口。

#### util (工具)
**功能：** 通用工具类库。
**关键类/文件：**
- `Utils.scala`: 系统工具函数。
- `Logging.scala`: 日志工具。
- `ThreadUtils.scala`: 线程工具。