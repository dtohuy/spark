# scheduler

**用途 (Purpose)**:
Spark 的核心调度系统。它将高层面的 RDD 依赖关系图 (DAG) 转换为可以并行执行的 Task，并将这些 Task 分配到集群上执行。

**主要文件/类 (Key Files/Classes)**:
- `DAGScheduler.scala`: 将宽依赖 (Shuffle) 切割成不同阶段 (Stage)，构建有向无环图 (DAG)，并管理容错。
- `TaskScheduler.scala`: 接收 Stage 划分出的 TaskSet，并负责将具体的 Task 派发到 Executor 上。
- `TaskSetManager.scala`: 管理一个特定 TaskSet 内任务的执行，处理数据本地性和推测执行。
- `ActiveJob.scala`: 代表一个提交并正在运行的 Action (作业)。
