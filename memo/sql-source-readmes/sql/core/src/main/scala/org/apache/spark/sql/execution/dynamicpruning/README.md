# Dynamic Partition Pruning (动态分区裁剪)

## 模块描述
实现动态分区裁剪 (DPP) 的物理执行支持逻辑。DPP 能在执行时利用维度表的过滤条件来裁剪事实表的分区，从而减少不必要的数据扫描。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `PartitionPruning.scala`
- `CleanupDynamicPruningFilters.scala`
- `PlanDynamicPruningFilters.scala`
- `RowLevelOperationRuntimeGroupFiltering.scala`

---
*这是对 `sql/core/src/main/scala/org/apache/spark/sql/execution/dynamicpruning` 的源码功能结构总结。*
