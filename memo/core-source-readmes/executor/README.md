# executor

**用途 (Purpose)**:
包含执行器 (Executor) 节点的内部工作逻辑。Executor 是在 Worker 节点上运行的进程，负责执行 Spark 任务并将结果返回给 Driver。

**主要文件/类 (Key Files/Classes)**:
- `Executor.scala`: Executor 的核心类，负责运行任务、管理内存和心跳。
- `CoarseGrainedExecutorBackend.scala`: Executor 的后端通信组件，处理与 Driver 的 RPC 通信。
- `TaskMetrics.scala`: 收集和管理任务运行时的各种度量指标。
