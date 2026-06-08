# Bucketing (分桶支持)

## 模块描述
支持针对写入数据进行按指定列分桶的物理执行和分区优化逻辑。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `DisableUnnecessaryBucketedScan.scala`
- `CoalesceBucketsInJoin.scala`

---
*这是对 `sql/core/src/main/scala/org/apache/spark/sql/execution/bucketing` 的源码功能结构总结。*
