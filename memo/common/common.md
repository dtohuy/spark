# Apache Spark `common/` 目录结构解析

`common/` 目录是 Apache Spark 的核心基础设施库，包含了 Spark 各核心模块所依赖的底层抽象和工具。它确保了代码的复用性和跨模块的一致性，是 Spark 能够高效、稳定运行的关键支撑。

## 1. `network-common` - 底层 RPC 与网络通信框架

`network-common` 是 Spark 的网络通信基石，提供了一个基于 Netty 的高性能 RPC 框架。

### 核心功能
- **零拷贝与高性能**：基于 Netty 的 `TransportContext` 实现了高效的数据传输。
- **安全通信**：内置 `crypto` 模块支持数据加密传输。
- **认证机制**：实现了 `sasl` (SASL/GSSAPI) 认证框架，确保跨节点通信的安全。
- **协议定义**：通过 `protocol` 包定义了标准化的 RPC 消息编解码格式。

### 关键文件
- `TransportContext.java`：网络传输的全局上下文，管理 Channel Handler 链表。
- `client/` 与 `server/`：分别封装了 `TransportClient` 和 `TransportServer`，是节点间数据交换的入口。
- `buffer/`：提供了 `NettyManagedBuffer` 等类，封装了可直接用于网络传输的 ByteBuf 逻辑。

## 2. `network-shuffle` - External Shuffle Service (ESS)

`network-shuffle` 提供了 **External Shuffle Service** 的核心实现，这是 Spark 解决 Shuffle 数据读写瓶颈的重要组件。

### 核心功能
- **Executor 外部化**：将 Shuffle 数据的管理职责从 Executor 转移到独立的服务进程，避免了 Executor 崩溃导致 Shuffle 文件不可读的问题。
- **动态注册与抓取**：通过 `BlockStoreClient` 和 `OneForOneBlockFetcher` 实现向 ESS 请求 Map 输出数据。
- **Block 推送 (PUSH-Based Shuffle)**：在较新版本的 Spark 中，支持 `OneForOneBlockPusher` 进行 Block 推送，提升性能。
- **Checksum 支持**：`checksum` 包提供了数据完整性校验，确保 Shuffle 数据在传输过程中的可靠性。

### 关键文件
- `ExternalBlockHandler.java`：处理来自 Executor 的各种 Block 请求（如 fetchShuffleBlock）。
- `ExternalShuffleBlockResolver.java`：负责将逻辑 Block ID 解析为磁盘上的物理文件。
- `RemoteBlockPushResolver.java`：处理基于推送的 Shuffle 合并与写入逻辑。

## 3. `unsafe` - Off-Heap 内存与直接内存操作

`unsafe` 模块封装了对 JVM 堆外内存（Off-Heap Memory）的操作，是 Spark 实现高性能内存管理的基础。

### 核心功能
- **堆外内存管理**：绕过了 JVM 堆内存管理的 GC 开销，实现近乎零延迟的内存读/写。
- **直接内存寻址**：通过 `Platform.java` 提供的接口，直接基于相对地址进行内存读写，极大提升了序列化/反序列化效率。
- **类型系统**：`types` 包实现了如 `UnsafeRow` 等高性能行格式，将数据以紧凑的二进制形式存储在堆外内存中。
- **内存对齐**：`UnsafeAlignedOffset` 确保数据按照 8 字节（64-bit）对齐，保证 CPU 高效访问。

### 关键文件
- `Platform.java`：核心类，封装了 `sun.misc.Unsafe` 的关键方法（如 `putLong`, `getLong`, `putObject`）。
- `memory/`：包含 `MemoryAllocator` 抽象和 `HMMS` (Hybrid Memory Manager) 的实现细节。
- `types/`：核心类型定义，特别是 `UnsafeRow`，是 Spark SQL 执行引擎的默认行格式。

## 4. `kvstore` - KV 存储抽象 (RocksDB & In-Memory)

`kvstore` 提供了一个简洁但强大的 Key-Value 存储抽象层，它同时支持内存存储和基于 RocksDB 的持久化存储，是 History Server 等 Spark 组件的数据后端。

### 核心功能
- **抽象层设计**：`KVStore` 接口定义了 `read`, `write`, `update`, `delete`, `iterator` 等核心操作。
- **双重实现**：
    - `InMemoryStore`：纯内存实现，适用于轻量级数据或测试环境。
    - `RocksDB`：基于高性能嵌入式 KV 数据库 RocksDB 的实现，适用于 History Server 等需要持久化大量 Application 事件和元数据的场景。
- **索引与视图**：通过 `KVIndex` 和 `KVStoreView` 提供了灵活的数据索引和多视角查询能力。
- **序列化抽象**：`KVStoreSerializer` 允许用户自定义键/值的序列化逻辑。

### 关键文件
- `KVStore.java`：定义了存储的核心 API。
- `RocksDB.java`：封装了 RocksDB JNI 调用的核心实现细节。
- `InMemoryStore.java`：纯 Java 实现的内存树状结构存储。
- `LevelDB.java`：虽然名为 LevelDB，其实现实际上映射到了 RocksDB 的逻辑，是 RocksDB 的前身或变体。

## 总结

`common/` 目录下的这些模块虽然不如 `core` 或 `sql` 那样直接面向用户计算逻辑，但它们提供了 Spark 运行时最关键的底层能力：**高效的网络通信、可靠的 Shuffle 数据管理、低延迟的内存操作以及稳定的状态持久化**。这些基础设施的稳定性和性能直接决定了整个 Spark 框架的运行效率。