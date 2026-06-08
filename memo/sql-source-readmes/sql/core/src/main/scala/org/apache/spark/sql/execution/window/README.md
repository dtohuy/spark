# Execution Window (窗口算子)

## 模块描述
包含分析型窗口函数（Window Functions）的物理执行节点，主要是 WindowExec。负责排序分组后的流式数据窗口帧计算和聚合运算。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `WindowExec.scala`
- `WindowFunctionFrame.scala`
- `WindowGroupLimitEvaluatorFactory.scala`
- `WindowEvaluatorFactory.scala`
- `WindowEvaluatorFactoryBase.scala`
- `BoundOrdering.scala`
- `WindowGroupLimitExec.scala`
- `WindowExecBase.scala`
- `AggregateProcessor.scala`

---
*这是对 `sql/core/src/main/scala/org/apache/spark/sql/execution/window` 的源码功能结构总结。*
