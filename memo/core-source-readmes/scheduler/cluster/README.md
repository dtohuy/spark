# 集群调度后端 (Cluster Scheduler Backend)

此目录包含了 Spark 调度器（Scheduler）在不同集群管理器（如 Standalone, YARN, Mesos, Kubernetes）上运行时的通用接口和实现，主要处理与 Executor 之间的粗粒度资源分配和通信。

## 关键类 (Key Classes)

*   **`CoarseGrainedSchedulerBackend`**: 粗粒度调度后端的基类。在粗粒度模式下，Executor 在应用程序启动时一次性申请并保持运行，直到应用程序结束。这个类负责在 Driver 端接收 Executor 的注册，并向它们分发任务（Task）。
*   **`StandaloneSchedulerBackend`**: 专门用于 Spark Standalone 集群模式的调度后端实现，负责与 Standalone 集群的 Master 和 Worker 进行通信。
*   **`ExecutorData`**: 存储了在 Driver 端记录的关于某个存活 Executor 的信息，包括它的 RPC 端点、可用核心数等。
