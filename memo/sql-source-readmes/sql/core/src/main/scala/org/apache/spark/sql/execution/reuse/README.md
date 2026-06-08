# Reuse (算子重用)

## 模块描述
负责在整个物理查询计划树中寻找相同的子查询或 Exchange 节点，进行结果重用 (ReuseExchange / ReuseSubquery)，避免重复计算。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `ReuseExchangeAndSubquery.scala`

---
*这是对 `sql/core/src/main/scala/org/apache/spark/sql/execution/reuse` 的源码功能结构总结。*
