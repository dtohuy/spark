# Hive ORC (格式兼容)

## 模块描述
主要存放基于 Hive SerDe 的遗留 ORC 数据格式解析支持代码。大部分原生 ORC 的优化支持在 core/datasources 中实现，这里主要是保证向下兼容的兜底逻辑。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `OrcFileFormat.scala`
- `OrcFileOperator.scala`

---
*这是对 `sql/hive/src/main/scala/org/apache/spark/sql/hive/orc` 的源码功能结构总结。*
