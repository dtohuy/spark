# Execution Aggregate (聚合算子)

## 模块描述
包含聚合操作相关的各种物理执行节点，主要包括 HashAggregateExec (基于哈希的聚合)、SortAggregateExec (基于排序的聚合) 和 ObjectHashAggregateExec。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `HashAggregateExec.scala`
- `SortAggregateExec.scala`
- `ObjectHashAggregateExec.scala`
- `AggregationIterator.scala`
- `AggregateCodegenSupport.scala`
- `ObjectAggregationMap.scala`
- `ObjectAggregationIterator.scala`
- `SortBasedAggregationIterator.scala`
- `UpdatingSessionsIterator.scala`
- `TungstenAggregationIterator.scala`
- `UpdatingSessionsExec.scala`
- `MergingSessionsExec.scala`

---
*这是对 `sql/core/src/main/scala/org/apache/spark/sql/execution/aggregate` 的源码功能结构总结。*
