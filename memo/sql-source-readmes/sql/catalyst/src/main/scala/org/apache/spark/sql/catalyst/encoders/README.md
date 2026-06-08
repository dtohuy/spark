# Encoders (编码器)

## 模块描述
包含 Spark SQL 的 Encoder 框架的实现，用于在 JVM 强类型对象（如 case class, JavaBean）和 Catalyst 内部二进制格式（InternalRow）之间进行高效的序列化和反序列化。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `ExpressionEncoder.scala`
- `RowEncoder.scala`
- `AgnosticEncoder.scala`
- `KryoSerializationCodecImpl.scala`
- `package.scala`
- `EncoderUtils.scala`

---
*这是对 `sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/encoders` 的源码功能结构总结。*
