# Catalyst Rules (规则执行引擎)

## 模块描述
提供 Catalyst 的规则转换引擎基础框架。包含 RuleExecutor 和 Rule，负责通过树遍历将一系列转换规则分批应用到树结构上，直至达到定点（固定不再变化）。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `RuleExecutor.scala`
- `Rule.scala`
- `RuleIdCollection.scala`
- `package.scala`
- `QueryExecutionMetering.scala`

---
*这是对 `sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/rules` 的源码功能结构总结。*
