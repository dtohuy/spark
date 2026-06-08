# Adaptive Query Execution (AQE, 自适应查询执行)

## 模块描述
包含 Spark 3.0 引入的自适应查询执行引擎。能够在运行期收集阶段性统计信息并动态调整后续执行计划，包括动态合并 Shuffle 分区、动态切换 Join 策略（如将 SortMergeJoin 转为 BroadcastJoin）和动态优化数据倾斜 (Skew Join)。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `AdaptiveSparkPlanExec.scala`
- `OptimizeSkewedJoin.scala`
- `CoalesceShufflePartitions.scala`
- `DynamicJoinSelection.scala`
- `InvalidAQEPlanException.scala`
- `ValidateSparkPlan.scala`
- `ShufflePartitionsUtil.scala`
- `PlanAdaptiveDynamicPruningFilters.scala`
- `AdaptiveSparkPlanHelper.scala`
- `InsertAdaptiveSparkPlan.scala`
- `AQEOptimizer.scala`
- `AQEShuffleReadRule.scala`

---
*这是对 `sql/core/src/main/scala/org/apache/spark/sql/execution/adaptive` 的源码功能结构总结。*
