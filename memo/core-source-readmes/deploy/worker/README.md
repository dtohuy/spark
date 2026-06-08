# Standalone Worker (独立模式 Worker)

此目录包含 Spark Standalone 集群管理器的 Worker 节点实现。Worker 节点运行在集群的每台机器上，负责管理本机的资源并启动 Executor。

## 关键类 (Key Classes)

*   **`Worker`**: Worker 节点的核心类。它向 Master 注册自己可用的资源（CPU、内存），并保持心跳。接收来自 Master 的命令，负责启动和停止 Executor 进程或 Driver 进程。
*   **`ExecutorRunner`**: 管理单个 Executor 进程的执行上下文。它负责实际生成系统命令来启动 Executor，并重定向其日志输出。
*   **`DriverRunner`**: 类似于 `ExecutorRunner`，用于在集群模式（cluster mode）下启动并管理 Driver 进程。
*   **`ui` 目录**: 包含了 Worker 节点的 Web UI 界面实现，用于展示该节点上运行的 Executor 和 Driver 的状态及日志。
