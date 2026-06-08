# Data Sources (数据源执行)

## 模块描述
包含 DataSource V1 和 V2 相关的物理执行逻辑。涵盖各类文件系统格式 (Parquet, ORC, JSON, CSV) 的扫描节点 (如 FileSourceScanExec) 和数据插入写出的执行。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `FileSourceScanExec.scala`
- `v2/BatchScanExec.scala`
- `InsertIntoHadoopFsRelationCommand.scala`
- `SaveIntoDataSourceCommand.scala`
- `SchemaPruning.scala`
- `AggregatePushDownUtils.scala`
- `OutputWriter.scala`
- `pathFilters.scala`
- `RecordReaderIterator.scala`
- `V1Writes.scala`
- `HadoopFsRelation.scala`
- `HadoopFileLinesReader.scala`
- `FileSourceStrategy.scala`

---
*这是对 `sql/core/src/main/scala/org/apache/spark/sql/execution/datasources` 的源码功能结构总结。*
