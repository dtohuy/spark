# Connect Client (客户端实现)

## 模块描述
包含了 Spark Connect 架构中的客户端部分（以 Scala 为主）。实现了 Dataset/DataFrame 接口封装，客户端的 SparkSession 创建逻辑，以及将本地操作转换为基于 Protobuf 定义的请求以发送到后端的实现层。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `SparkSession.scala`
- `Dataset.scala`
- `SparkConnectClient.scala`
- `HiveClientImpl.scala`
- `IsolatedClientLoader.scala`
- `HiveShim.scala`
- `package.scala`
- `HiveClient.scala`

---
*这是对 `sql/hive/src/main/scala/org/apache/spark/sql/hive/client` 的源码功能结构总结。*
