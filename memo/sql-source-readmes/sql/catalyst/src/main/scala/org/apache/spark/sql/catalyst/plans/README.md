# Catalyst Plans (查询计划抽象)

## 模块描述
包含查询计划的基础节点定义，分为逻辑计划 (logical) 和物理计划 (physical) 的抽象基类，如 LogicalPlan。描述了各种关系代数算子。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `logical/LogicalPlan.scala`
- `logical/basicLogicalOperators.scala`
- `physical/PhysicalPlan.scala`
- `physical/partitioning.scala`
- `DescribeCommandSchema.scala`
- `NormalizePlan.scala`
- `ReferenceAllColumns.scala`
- `AliasAwareOutputExpression.scala`
- `joinTypes.scala`
- `QueryPlan.scala`
- `package.scala`

---
*这是对 `sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/plans` 的源码功能结构总结。*
