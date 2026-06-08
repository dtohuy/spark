# Execution Analysis (物理计划检查)

## 模块描述
包含在查询计划执行阶段特定的规则检查，例如检测计划中是否有不受支持的算子组合。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `DetectAmbiguousSelfJoin.scala`
- `ResolveMergeIntoSchemaEvolution.scala`
- `IntegralDivisionTypeCoercion.scala`
- `CollationTypeCasts.scala`
- `AlreadyExistException.scala`
- `ResolveTableConstraints.scala`
- `TypeCheckResult.scala`
- `ResolveWithCTE.scala`
- `view.scala`
- `AnsiGetDateFieldOperationsTypeCoercion.scala`
- `ExtractDistributedSequenceID.scala`

---
*这是对 `sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/analysis` 的源码功能结构总结。*
