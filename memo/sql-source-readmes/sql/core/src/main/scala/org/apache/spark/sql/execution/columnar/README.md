# Columnar (列式处理)

## 模块描述
包含列式执行相关的转换物理节点，如 RowToColumnarExec 和 ColumnarToRowExec。它实现了从行存转到列式批处理 (ColumnarBatch) 运算的桥接。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `RowToColumnarExec.scala`
- `ColumnarToRowExec.scala`
- `InMemoryTableScanExec.scala`
- `GenerateColumnAccessor.scala`
- `ColumnAccessor.scala`
- `NullableColumnBuilder.scala`
- `ColumnStats.scala`
- `NullableColumnAccessor.scala`
- `InMemoryRelation.scala`
- `ColumnType.scala`
- `ColumnBuilder.scala`

---
*这是对 `sql/core/src/main/scala/org/apache/spark/sql/execution/columnar` 的源码功能结构总结。*
