# Network Yarn 模块

`network-yarn` 模块提供了 Apache Spark 在 YARN 上运行时的外部 Shuffle 服务（External Shuffle Service）实现。

## 主要功能
- **YARN Auxiliary Service 集成**: 实现了 YARN 的 `AuxiliaryService` 接口，使 Spark 的外部 Shuffle 服务能够作为 NodeManager 中的长期运行的附属服务运行。
- **配置管理**: 继承和覆盖 Hadoop/YARN 的配置（通过 `HadoopConfigProvider`），并支持使用单独的 `spark-shuffle-site.xml` 配置文件。
- **动态端口获取**: 允许 Spark 应用通过 YARN 的环境变量获取分配给 Shuffle 服务的动态端口。
- **安全认证**: 支持配置和集成 SASL 认证及权限管理，确保不同 Spark 应用之间的 Shuffle 数据隔离。
- **状态恢复**: 支持在 NodeManager 重启期间恢复注册的 Spark executor 的状态信息。

## 关键类
- `YarnShuffleService`: 核心类，继承自 YARN 的 `AuxiliaryService`。它包装了 `ExternalBlockHandler` 和 `TransportServer`，负责服务的启动、停止、初始化及接收应用/容器的启停事件。
- `YarnShuffleServiceMetrics`: 用于收集和报告 Shuffle 服务的度量信息（Metrics）到 YARN NodeManager 的 metrics2 系统。

## 目录结构
该模块主要位于 `org.apache.spark.network.yarn` 及其子包下。