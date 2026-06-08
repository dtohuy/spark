# Connect Server (服务端实现)

## 模块描述
Spark Connect 架构的 Server 端实现。负责启动 gRPC 服务监听客户端请求，并执行请求解析（将 Proto 请求转换为 Catalyst Plan）、执行作业提交，并以流式/分批方式返回运算结果给客户端。

## 关键类与文件
此目录下包含以下重要源码文件与子模块（部分核心内容）：

- `SparkConnectService.scala`
- `SparkConnectPlanner.scala`
- `ExecutePlanResponseSender.scala`
- `SessionHolder.scala`
- `pom.xml`
- `README.md`

---
*这是对 `sql/connect/server` 的源码功能结构总结。*
