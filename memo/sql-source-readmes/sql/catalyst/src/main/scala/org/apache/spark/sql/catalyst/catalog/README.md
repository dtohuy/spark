# Catalyst Catalog (目录管理)

## 模块描述
包含管理数据库、表、视图、分区和函数的系统目录相关接口和实现。它处理与外部系统（如 Hive Metastore）交互的元数据抽象接口。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `SessionCatalog.scala`
- `ExternalCatalog.scala`
- `Catalog.scala`
- `FunctionRegistry.scala`
- `SQLFunction.scala`
- `RoutineLanguage.scala`
- `GlobalTempViewManager.scala`
- `SqlScriptingContextManager.scala`
- `UserDefinedFunction.scala`
- `FunctionExpressionBuilder.scala`
- `InvalidUDFClassException.scala`
- `UserDefinedFunctionErrors.scala`

---
*这是对 `sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/catalog` 的源码功能结构总结。*
