# Catalyst Parser (解析器)

## 模块描述
基于 ANTLR4 实现的 SQL 语法解析器。负责将 SQL 纯文本解析转换成未解析的逻辑计划树 (Unresolved Logical Plan) 和表达式树。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `AstBuilder.scala`
- `CatalystSqlParser.scala`
- `ParseDriver.scala`
- `ParserInterface.scala`
- `AbstractSqlParser.scala`
- `package.scala`
- `ParserUtils.scala`
- `SubstituteParamsParser.scala`
- `ParameterContext.scala`
- `ParameterHandler.scala`

---
*这是对 `sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/parser` 的源码功能结构总结。*
