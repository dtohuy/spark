# Catalyst Optimizer (优化器)

## 模块描述
包含基于规则 (Rule-Based) 的优化器核心实现。负责对解析后的逻辑计划进行启发式优化，包括谓词下推、列裁剪、常量折叠、Join 重排序等操作，以生成更加高效的优化版逻辑计划。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `Optimizer.scala`
- `rules.scala`
- `EliminateOuterJoin.scala`
- `PushDownPredicates.scala`
- `ColumnPruning.scala`
- `UpdateFields.scala`
- `EliminateWindowPartitions.scala`
- `EliminateSQLFunctionNode.scala`
- `NormalizeFloatingNumbers.scala`
- `NestedColumnAliasing.scala`
- `UnwrapCastInBinaryComparison.scala`
- `objects.scala`
- `OptimizeJoinCondition.scala`
- `PropagateEmptyRelation.scala`
- `OptimizeCsvJsonExprs.scala`

---
*这是对 `sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/optimizer` 的源码功能结构总结。*
