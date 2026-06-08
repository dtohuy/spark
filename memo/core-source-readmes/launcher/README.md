# launcher

**用途 (Purpose)**:
提供程序化启动 Spark 应用的后端实现。与底层的 `org.apache.spark.launcher` Java 包配合使用。

**主要文件/类 (Key Files/Classes)**:
- `LauncherBackend.scala`: 负责与 Launcher 客户端通信，报告应用状态。
- `SparkSubmitArgumentsParser.scala`: 解析并验证传递给 spark-submit 的参数。
