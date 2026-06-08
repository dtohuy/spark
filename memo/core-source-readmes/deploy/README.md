# deploy

**用途 (Purpose)**:
包含集群部署相关的代码，支持各种资源管理器（Standalone, YARN, Mesos, Kubernetes）。负责应用程序的提交、集群组件（Master, Worker）的启动和管理。

**主要文件/类 (Key Files/Classes)**:
- `SparkSubmit.scala`: `spark-submit` 脚本的入口点，负责解析参数并启动应用。
- `master/`: Standalone 集群模式的 Master 节点实现。
- `worker/`: Standalone 集群模式的 Worker 节点实现。
- `Client.scala`: 客户端向集群提交应用的逻辑。
