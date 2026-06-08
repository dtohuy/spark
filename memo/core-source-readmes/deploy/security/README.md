# 部署安全 (Deploy Security)

此目录包含与 Spark 应用程序在部署环境（尤其是基于 Hadoop 的环境如 YARN 或 Kubernetes）中获取和管理安全凭证（如 Hadoop Delegation Tokens）相关的组件。

## 关键类 (Key Classes)

*   **`HadoopDelegationTokenManager`**: 管理获取 Hadoop 委托令牌的核心类。它会调度在凭证过期前进行刷新，以确保长期运行的应用程序（如 Streaming 作业）可以持续访问安全集群资源（如 HDFS, HBase, Hive）。
*   **`HadoopFSDelegationTokenProvider` / `HBaseDelegationTokenProvider`**: 具体的凭证提供者实现，分别负责获取 HDFS 和 HBase 的委托令牌。
