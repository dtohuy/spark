# Spark Common 模块指南

这是 Apache Spark Common (Common 项目下各子模块) 的文档索引。以下是各个主要模块的简要说明及对应文档链接：

## 基础工具类
- [**Utils**](utils/README.md): Spark 的核心 Scala 工具库，提供错误处理、系统配置、日志管理、集合操作、版本解析等基础能力。
- [**Utils-Java**](utils-java/README.md): 纯 Java 编写的基础工具类和接口，主要为 Spark Java API 提供函数式接口、结构化日志 (MDC)、字节单位转换及其他基础辅助方法。
- [**Tags**](tags/README.md): Spark 的公共 API 标注定义模块，通过注解 (如 `@Stable`, `@Evolving`, `@Private`) 控制接口的稳定性、可见性和生命周期。

## 网络传输
- [**Network Common**](network-common/README.md): Spark 底层网络通信的核心依赖，基于 Netty 构建，提供高效的数据流式传输、RPC 控制、零拷贝及 SSL 加密能力。
- [**Network Shuffle**](network-shuffle/README.md): Spark 外部 Shuffle 服务的核心实现，用于从远程节点拉取 Shuffle 数据和管理块元数据。
- [**Network Yarn**](network-yarn/README.md): YARN 上的外部 Shuffle 服务实现，集成 YARN `AuxiliaryService`，提供安全认证、动态端口及状态恢复。

## 内存与存储
- [**Unsafe**](unsafe/README.md): 核心底层支持模块，提供直接内存操作 (Off-heap)、高速 UTF-8 字符串处理、字节数组位操作和快速哈希计算。
- [**KVStore**](kvstore/README.md): 本地键值对存储抽象层，支持 RocksDB 持久化和内存存储，提供自动序列化与基于注解的索引管理功能。

## 数据结构与算法
- [**Sketch**](sketch/README.md): 概率数据结构模块，包含布隆过滤器 (BloomFilter) 和 Count-Min Sketch，用于极小空间成本的近似集合检测和频率估计。
- [**Variant**](variant/README.md): 针对半结构化数据 (如 JSON) 的 Variant 类型 Java 原生实现，支持动态解析、二进制自描述存储及数据拆解 (Shredding) 机制。
