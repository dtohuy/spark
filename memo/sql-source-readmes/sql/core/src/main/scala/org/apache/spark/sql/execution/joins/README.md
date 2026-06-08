# Execution Joins (连接操作)

## 模块描述
包含所有支持的 Join 物理执行算法，包括 BroadcastHashJoinExec (广播哈希), SortMergeJoinExec (排序归并), ShuffledHashJoinExec (混洗哈希), BroadcastNestedLoopJoinExec 等。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `BroadcastHashJoinExec.scala`
- `SortMergeJoinExec.scala`
- `ShuffledHashJoinExec.scala`
- `BroadcastNestedLoopJoinExec.scala`
- `SymmetricHashJoinExec.scala`
- `StoragePartitionJoinParams.scala`
- `CartesianProductExec.scala`
- `ShuffledJoin.scala`
- `JoinCodegenSupport.scala`
- `SortMergeJoinEvaluatorFactory.scala`
- `HashJoin.scala`
- `BaseJoinExec.scala`

---
*这是对 `sql/core/src/main/scala/org/apache/spark/sql/execution/joins` 的源码功能结构总结。*
