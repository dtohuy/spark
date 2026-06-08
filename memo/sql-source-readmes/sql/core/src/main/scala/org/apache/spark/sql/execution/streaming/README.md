# Execution Streaming (流执行引擎)

## 模块描述
Structured Streaming 的执行物理核心。包含处理无界数据的微批次引擎 (MicroBatchExecution)、连续处理引擎 (ContinuousExecution) 以及管理状态后端的物理节点 (StateStoreSaveExec)。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `MicroBatchExecution.scala`
- `ContinuousExecution.scala`
- `StateStoreSaveExec.scala`
- `StateStoreRestoreExec.scala`
- `StreamExecution.scala`
- `Source.scala`
- `legacy.scala`
- `console.scala`
- `Sink.scala`
- `StreamingErrors.scala`
- `StreamingQueryPlanTraverseHelper.scala`
- `ManifestFileCommitProtocol.scala`

---
*这是对 `sql/core/src/main/scala/org/apache/spark/sql/execution/streaming` 的源码功能结构总结。*
