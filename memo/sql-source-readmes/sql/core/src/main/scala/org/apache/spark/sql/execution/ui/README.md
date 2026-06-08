# Execution UI (SQL 界面)

## 模块描述
实现 Spark 监控界面中的 'SQL / DataFrame' 选项卡。它负责将物理执行计划 (SparkPlan) 渲染为带有指标的 DAG 可视化图表。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `SQLAppStatusListener.scala`
- `SparkPlanGraph.scala`
- `SQLTab.scala`
- `SQLListener.scala`
- `StreamingQueryStatusStore.scala`
- `AllExecutionsPage.scala`
- `StreamingQueryHistoryServerPlugin.scala`
- `ExecutionPage.scala`
- `SQLHistoryServerPlugin.scala`
- `SQLAppStatusStore.scala`

---
*这是对 `sql/core/src/main/scala/org/apache/spark/sql/execution/ui` 的源码功能结构总结。*
