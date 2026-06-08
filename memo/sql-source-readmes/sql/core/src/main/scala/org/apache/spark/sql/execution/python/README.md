# Python Execution (Python 算子)

## 模块描述
负责实现执行 Python UDF / Pandas UDF 相关的物理执行算子。它管理并启动 Python Worker，通过 socket 传递 Arrow 格式或 Pickle 数据。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `ArrowEvalPythonExec.scala`
- `AggregateInPandasExec.scala`
- `MapInPandasExec.scala`
- `WindowInPandasExec.scala`
- `CoGroupedArrowPythonRunner.scala`
- `PythonWorkerLogsExec.scala`
- `EvaluatePython.scala`
- `UserDefinedPythonFunction.scala`
- `ArrowEvalPythonUDTFExec.scala`
- `BatchEvalPythonUDTFExec.scala`
- `FlatMapGroupsInPandasExec.scala`
- `BatchEvalPythonExec.scala`
- `MapInBatchExec.scala`

---
*这是对 `sql/core/src/main/scala/org/apache/spark/sql/execution/python` 的源码功能结构总结。*
