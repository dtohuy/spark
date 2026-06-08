# 本地调度后端 (Local Scheduler Backend)

此目录包含 Spark 本地模式（Local Mode）的调度器后端实现。在本地模式下，Spark 的所有组件（Driver 和 Executor）都运行在同一个 JVM 进程中，主要用于开发、测试和轻量级作业。

## 关键类 (Key Classes)

*   **`LocalSchedulerBackend`**: 本地模式的调度后端。它在本地 JVM 中模拟一个或多个 Executor 线程来执行任务，不需要进行网络通信即可完成任务的分配和状态更新，使得本地调试极为方便。
