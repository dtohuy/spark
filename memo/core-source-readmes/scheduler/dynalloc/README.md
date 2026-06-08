# 动态分配调度 (Dynamic Allocation Scheduler)

此目录包含与 Spark 动态资源分配（Dynamic Resource Allocation）相关的逻辑。动态分配允许 Spark 应用程序根据工作负载自动请求和释放 Executor 资源。

## 关键类 (Key Classes)

*   **`ExecutorMonitor`**: 监控 Executor 状态的类。它会跟踪哪些 Executor 是空闲的、哪些正在运行任务，以及 Executor 上是否存储有缓存的 RDD 数据或 Shuffle 数据。基于这些监控信息，系统可以决定是否安全地释放某个空闲的 Executor，或者是否需要请求更多的 Executor 来处理积压的任务。
