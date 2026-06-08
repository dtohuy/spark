# Execution Command (命令执行)

## 模块描述
包含各类数据定义语言 (DDL) 及其它控制命令的物理执行逻辑。诸如表创建、表删除、缓存表、清除缓存、管理数据库等。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `DataWritingCommandExec.scala`
- `CreateDataSourceTableCommand.scala`
- `CacheTableCommand.scala`
- `SetCommand.scala`
- `DescribeRelationJsonCommand.scala`
- `SetNamespaceCollation.scala`
- `DataWritingCommand.scala`
- `functions.scala`
- `AnalyzeTablesCommand.scala`
- `ddl.scala`
- `commands.scala`
- `AnalyzePartitionCommand.scala`
- `AnalyzeColumnCommand.scala`

---
*这是对 `sql/core/src/main/scala/org/apache/spark/sql/execution/command` 的源码功能结构总结。*
