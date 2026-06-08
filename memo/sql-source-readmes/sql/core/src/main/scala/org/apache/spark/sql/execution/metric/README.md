# Execution Metric (度量指标)

## 模块描述
包含 SQL 物理操作特有的度量指标管理（SQLMetrics）。记录执行时长、处理行数、Shuffle 字节数等，并在 Spark UI 的 SQL 页面进行可视化渲染展示。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `SQLMetrics.scala`
- `CustomMetrics.scala`
- `SQLShuffleMetricsReporter.scala`
- `SQLMetricInfo.scala`

---
*这是对 `sql/core/src/main/scala/org/apache/spark/sql/execution/metric` 的源码功能结构总结。*
