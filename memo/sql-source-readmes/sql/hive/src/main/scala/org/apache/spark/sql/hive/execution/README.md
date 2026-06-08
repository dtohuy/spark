# Hive Execution (执行逻辑)

## 模块描述
包含与 Hive 紧密相关的特定物理执行计划和命令，例如专用于写数据到 Hive 表的 InsertIntoHiveTable，以及创建/修改 Hive 表元数据的具体执行脚本。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `InsertIntoHiveTable.scala`
- `HiveTableScanExec.scala`
- `CreateHiveTableAsSelectCommand.scala`
- `InsertIntoHiveDirCommand.scala`
- `SaveAsHiveFile.scala`
- `PruneHiveTablePartitions.scala`
- `HiveOptions.scala`
- `HiveScriptTransformationExec.scala`
- `HiveTempPath.scala`
- `HiveFileFormat.scala`
- `V1WritesHiveUtils.scala`

---
*这是对 `sql/hive/src/main/scala/org/apache/spark/sql/hive/execution` 的源码功能结构总结。*
