# Apache Spark Core 模块架构解析

Apache Spark 是一个强大的分布式数据处理引擎，而 `core` 模块是其最核心的基础。它提供了 Spark 的基础执行环境，负责作业调度、内存管理、存储管理、任务分发、容错处理等关键功能。

本文档旨在通过分析 `core` 模块的源码结构和核心组件，深入解析 Spark 的运行机制。

## 1. Core 模块整体架构

Spark Core 的主要职责是提供底层的分布式计算引擎，对上层提供 API（如 RDD 操作），对下层抽象集群资源（如 Local, Standalone, YARN, K8s 等）。

在源码结构中，核心逻辑主要位于 `core/src/main/scala/org/apache/spark/` 目录下。主要的子包及其职责如下：

*   **`rdd`**: 弹性分布式数据集 (Resilient Distributed Dataset) 的实现，这是 Spark 最基础的抽象。
*   **`scheduler`**: 负责作业调度的核心逻辑，包含 `DAGScheduler` (作业拆分为 Stage) 和 `TaskScheduler` (将 Stage 中的 Task 分配到 Executor)。
*   **`storage`**: 负责数据存储的模块，包含 `BlockManager` (在内存和磁盘中管理数据块)。
*   **`memory`**: 负责内存管理的模块，包含 `MemoryManager` (管理执行内存和存储内存)。
*   **`network` / `rpc`**: 负责节点间网络通信和远程过程调用 (RPC)。
*   **`shuffle`**: 负责处理 Shuffle 过程 (Map 端输出到 Reduce 端获取的数据交换)。
*   **`deploy`**: 负责 Spark 作业的提交和集群部署 (Standalone 模式等)。
*   **`executor`**: 运行在工作节点上的执行器逻辑。

## 2. 核心组件解析

### 2.1 SparkContext 与 SparkEnv

*   **`SparkContext`**: 是 Spark 应用程序的入口。它负责连接 Spark 集群，创建 RDD、累加器和广播变量。当你启动一个 Spark 应用时，首先创建的就是 SparkContext 对象。它持有了对核心服务（如 DAGScheduler, TaskScheduler, SparkEnv）的引用。
*   **`SparkEnv`**: 包含了 Spark 实例（Driver 或 Executor）运行所需的所有核心组件。无论是 Driver 还是 Executor，启动时都会创建一个对应的 SparkEnv 对象。它封装了 RPC 环境、Serializer、BroadcastManager、MapOutputTracker、BlockManager、MemoryManager、MetricsSystem 等。

### 2.2 RDD (Resilient Distributed Dataset)

RDD 位于 `org.apache.spark.rdd` 包下。它是 Spark 对分布式数据集的抽象，具有以下五个关键特征（定义在 `RDD.scala` 中）：

1.  **分片列表 (A list of partitions)**: 数据被划分为多个分区，分布在集群中。
2.  **计算函数 (A function for computing each split)**: 作用于每个数据分区的计算逻辑。
3.  **依赖列表 (A list of dependencies on other RDDs)**: RDD 之间的血缘关系 (Lineage)，用于容错。依赖分为窄依赖 (Narrow Dependency) 和宽依赖/Shuffle 依赖 (Shuffle Dependency)。
4.  **可选的分区器 (Optionally, a Partitioner for key-value RDDs)**: 用于决定键值对数据如何分发 (如 HashPartitioner)。
5.  **可选的首选位置列表 (Optionally, a list of preferred locations to compute each split on)**: 数据本地性原则，倾向于将计算任务发送到数据所在的节点。

### 2.3 调度系统：DAGScheduler & TaskScheduler

调度系统位于 `org.apache.spark.scheduler` 包下，主要负责将用户的 RDD 操作转换为可以在集群上执行的任务。

*   **`DAGScheduler`**:
    *   **职责**: 面向 Stage 的调度器。它计算作业的 DAG（有向无环图），并追踪 RDD 的血缘关系。
    *   **核心逻辑**: 当发生 Action 操作（如 `collect`, `save`）时，`SparkContext` 会向 DAGScheduler 提交一个 Job。DAGScheduler 从该 RDD 往回推，遇到宽依赖 (Shuffle Dependency) 就划分出一个新的 Stage，遇到窄依赖则将操作流水线化 (Pipeline) 合并到同一个 Stage 中。
    *   **输出**: 最终将作业划分为一个包含 `TaskSet` 列表的 Stage DAG，并将每个 `TaskSet`（通常对应一个 Stage 的一组任务）提交给 TaskScheduler。

*   **`TaskScheduler`**:
    *   **职责**: 面向 Task 的底层调度器。它从 DAGScheduler 接收 `TaskSet`，负责将这些 Task 分配给集群中的 Executor 执行。
    *   **核心逻辑**: 它根据数据本地性要求（从 DAGScheduler 获取），通过特定的调度算法（如 FIFO 或 Fair）在就绪的 Task 和可用资源之间进行匹配。它还负责处理任务失败重试和推测执行 (Speculative Execution，运行缓慢任务的备份)。
    *   **SchedulerBackend**: TaskScheduler 通常与一个 `SchedulerBackend` 配合工作（如 `StandaloneSchedulerBackend`, `YarnSchedulerBackend`），后者负责与底层的资源管理器交互，获取集群资源并在 Executor 启动 Task。

### 2.4 存储系统：BlockManager

存储模块位于 `org.apache.spark.storage` 下，主要由 `BlockManager` 负责。

*   **`BlockManager`**: 运行在每个节点（Driver 和所有 Executor）上，负责管理和提供本地和远程的数据块 (Block)。
*   **职责**: 处理对数据的 put 和 get 操作。数据可以存储在内存 (MemoryStore) 或磁盘 (DiskStore) 中。
*   **交互**: 节点上的 BlockManager 会向 Driver 端中心的 `BlockManagerMaster` 注册并汇报 Block 的状态，从而实现全集群 Block 信息的追踪。
*   **用途**: RDD 缓存 (Cache/Persist)、Shuffle 数据的写入和读取、广播变量的存储等都依赖 BlockManager。

### 2.5 内存管理：MemoryManager

内存管理模块位于 `org.apache.spark.memory` 下。早期 Spark 使用静态内存管理，从 Spark 1.6 开始引入了统一内存管理 (`UnifiedMemoryManager`)。

*   **`MemoryManager`**: 负责在 JVM 内划分和分配内存给两种主要用途：
    *   **执行内存 (Execution Memory)**: 用于在 Shuffle、Join、Sort 和 Aggregation 期间计算所需的内存。
    *   **存储内存 (Storage Memory)**: 用于缓存 RDD 数据 (Cache) 和广播变量。
*   **UnifiedMemoryManager 特性**: 存储内存和执行内存共享同一块空间，可以动态借用。如果执行内存不足，它可以驱逐 (Evict) 存储内存中的块（如果对方借用了自己的空间），反之亦然（但在某些策略下可能受到限制）。这种机制大大提高了内存利用率并减少了 OOM 的风险。

## 3. 核心执行流程概览

一个典型的 Spark 任务从提交到执行完成的流程如下：

1.  **应用启动**: 用户初始化 `SparkContext`，Driver 进程启动。同时创建 `SparkEnv`，初始化 `DAGScheduler`, `TaskScheduler` 和通信环境。通过 Backend 向集群申请资源启动 Executor。
2.  **构建 DAG**: 用户代码调用一系列 RDD 的 Transformation（如 map, filter），构建出 RDD 的血缘关系图 (Lineage/DAG)。这些操作是惰性的 (Lazy)。
3.  **触发执行**: 用户调用 Action 算子（如 count, collect）。`SparkContext` 调用 `DAGScheduler.runJob()` 提交作业。
4.  **划分 Stage**: `DAGScheduler` 根据宽依赖将 DAG 划分为多个 Stage。
5.  **提交 TaskSet**: `DAGScheduler` 按依赖顺序，将准备好的 Stage 封装为 `TaskSet` 提交给 `TaskScheduler`。
6.  **任务调度与分配**: `TaskScheduler` 根据调度算法和数据本地性，将 `TaskSet` 中的具体 Task 分配到合适的 Executor 上运行。
7.  **任务执行**: Executor 的 `ThreadPool` 执行 Task 的 `run()` 方法。Task 开始计算，可能涉及从 HDFS 读数据、从 `BlockManager` 读缓存或进行 Shuffle 操作（涉及网络数据拉取）。计算过程中的内存需求由 `MemoryManager` 统一管理。
8.  **结果收集**: Task 运行完毕后向 Driver 汇报状态。如果有结果返回，也会传回 Driver。当所有 Stage 成功完成，Job 结束。

## 总结

Spark Core 模块通过优雅的抽象（如 RDD 表示数据，DAG 表示计算逻辑）和高效的组件协作（调度系统管理计算，存储和内存系统管理状态），实现了一个高性能、可容错的分布式计算引擎。理解这些核心组件及其交互是掌握 Spark 调优和问题排查的关键。
