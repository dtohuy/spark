# Standalone Master (独立模式 Master)

此目录包含 Spark Standalone 集群管理器（独立集群模式）的 Master 节点实现。Master 是集群的大脑，负责管理集群资源和调度应用程序。

## 关键类 (Key Classes)

*   **`Master`**: 主控制节点的核心类。它负责接收和管理 Worker 节点的注册、监控它们的心跳、接收客户端提交的应用程序（Application），并将 Worker 的资源（CPU 和内存）分配给这些应用程序。
*   **`ApplicationInfo` / `WorkerInfo`**: 内部状态类，用于在 Master 中维护当前注册的 Application 和 Worker 的元数据及状态。
*   **`PersistenceEngine` (及其子类 `ZooKeeperPersistenceEngine`, `FileSystemPersistenceEngine` 等)**: 用于 Master 高可用（HA）的持久化引擎。当活动的 Master 发生故障时，备用 Master 可以从这里读取集群状态进行恢复。
*   **`ui` 目录**: 包含了 Master 节点的 Web UI 界面实现，用于展示集群、Worker 和 Application 的状态。
