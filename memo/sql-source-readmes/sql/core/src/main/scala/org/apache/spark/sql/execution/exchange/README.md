# Execution Exchange (数据交换/Shuffle)

## 模块描述
包含与数据重分区 (Shuffle) 和广播操作相关的核心物理节点：ShuffleExchangeExec 和 BroadcastExchangeExec，实现跨节点的数据分发与交换。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `ShuffleExchangeExec.scala`
- `BroadcastExchangeExec.scala`
- `EnsureRequirements.scala`
- `ValidateRequirements.scala`
- `Exchange.scala`

---
*这是对 `sql/core/src/main/scala/org/apache/spark/sql/execution/exchange` 的源码功能结构总结。*
