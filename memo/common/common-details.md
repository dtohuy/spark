# Apache Spark 公共模块 (common) 子目录详解

## 目录结构
位于 `common/`。

## 核心子目录与功能

### 1. kvstore (键值存储)
**功能：** 提供基于磁盘和内存的 KV 存储接口，用于 Spark History Server 和 UI 存储应用元数据、事件和 RDD 血统信息。
**关键类/文件：**
- `KVStore.java`: 核心接口，定义 get, put, delete, view 等基本操作。
- `InMemoryStore.java`: 基于 Java 集合的内存实现，适用于测试和小数据量。
- `RocksDB.java`: 基于 RocksDB 的持久化实现，提供高效的读写性能。

### 2. network-common (网络通信公共层)
**功能：** 提供基于 Netty 的底层网络通信框架，支持高效的数据传输和 RPC。
**关键类/文件：**
- `TransportClient.java`: 客户端类，用于向远程服务器发送请求。
- `TransportServer.java`: 服务端类，监听和处理来自客户端的请求。
- `TransportPipelineHandler.java`: Netty ChannelPipeline 中的处理器。
- `TransportFrameDecoder.java`: 基于 KRYO 的帧解码器。
- `buffer`: 提供了 `ManagedBuffer` 等接口来封装数据来源。

### 3. network-shuffle (Shuffle 同步服务)
**功能：** 提供外部化的 Shuffle 服务，允许 Executor 之间通过 HTTP 高效地传输 Shuffle 数据，减轻 Executor 的负担。
**关键类/文件：**
- `ShuffleTransport.java`: 管理 Shuffle 数据块的下载。
- `ShuffleClient.java`: 客户端实现，负责抓取 map 输出。
- `MergedMetadata.java`: 管理合并后的 Shuffle 元数据。
- `protocol`: 定义了 `ChunkFetch` 等 Shuffle 同步协议消息。
- `checksum`: Shuffle 数据校验和计算。

### 4. unsafe (unsafe 操作与内存管理)
**功能：** 封装 JDK `sun.misc.Unsafe` 操作，提供对堆外内存的直接操作能力，是 Spark 高性能序列化 (如 Tungsten) 的基石。
**关键类/文件：**
- `Platform.java`: 封装了 `Unsafe` 的 `allocateMemory`, `freeMemory`, `copyMemory` 等方法。
- `memory`: 实现了 `MemoryBlock` 和 `MemoryLocation`，用于管理精确的内存地址。
- `hash`: 提供了 Murmur3 哈希等非加密哈希实现。
- `types`: 封装了 `ByteArrayMethods` 等用于处理字节数组的 intrinsic 方法。
- `array`: 处理不安全的数组操作。

### 5. sketch (Sketch 算法)
**功能：** 实现概率数据结构和 Sketch 算法，用于在超大规模数据集上进行高效的单通 (Single-pass) 统计和近似查询。
**关键类/文件：**
- `CountMinSketch.java`: Count-Min Sketch 实现，用于频率估计。
- `HyperLogLog.java`: HyperLogLog 算法，用于大规模基数 (Cardinality) 估计。
- `BloomFilter.java`: Bloom Filter 实现，用于集合成员检测。
- `MurmurHash3.java`: 统一的哈希函数，用于生成 Sketch 索引。

### 6. 其他重要子目录

#### utils (通用工具)
**功能：** 跨模块共享的工具类。
**关键类/文件：**
- `Logging.scala`: 统一的日志trait。
- `Timer.scala`: 统计执行时间的计时器。
- `CollectionsUtils.scala`: 集合操作工具。

#### utils-java (Java 工具)
**功能：** 提供 Java 特定的工具方法。
**关键类/文件：**
- `JavaUtils.java`: 封装了 Java 与 Scala 互操作中常用的工具方法。

#### variant (变体类型)
**功能：** 实现 Spark 的 Variant 类型，这是一种紧凑且可扩展的数据类型，用于优化存储和传输。
**关键类/文件：**
- `VariantType.java`: 定义 Variant 数据类型的枚举。
- `Variant.java`: 核心 Variant 值类型。

#### tags (资源标记)
**功能：** 支持对 Spark 资源进行标记和分组。
**关键类/文件：**
- `ResourceRequest.java`: 资源请求模型。
- `ResourceProfile.java`: 定义资源配置文件。

#### network-yarn (Yarn 网络扩展)
**功能：** 在 Yarn 环境下提供特定的 Shuffle 同步能力。
**关键类/文件：**
- `YarnShuffleService.java`: 与 Yarn NodeManager 集成的外部 Shuffle 服务实现。