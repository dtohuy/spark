# Network Common 模块

`network-common` 模块是 Apache Spark 底层网络通信的核心依赖，构建在 Netty 之上，提供了高效、低延迟的数据传输能力。

## 主要功能
- **高效的数据传输**: 支持数据块（Chunk）的流式传输，适用于 Shuffle、Block 传输等场景。
- **双平面通信**: 区分控制平面（RPC）和数据平面（Block Fetch）。
- **零拷贝支持**: 在非加密场景下支持零拷贝 IO，提升大文件传输性能。
- **安全传输**: 提供基于 SSL/TLS 的加密传输能力 (`SSLFactory`)。
- **多协议支持**: 基于自定义的 `Message` 协议体系，支持 RPC、流式数据传输、块获取等多种消息类型。
- **资源管理**: 集成了内存管理和连接池化。

## 关键类和子包
- `TransportContext`: 核心上下文，管理服务器、客户端工厂和 Netty Pipeline 的初始化。
- `TransportClient`: 低层次客户端，用于请求数据块或发送 RPC。
- `TransportClientFactory`: 生产 `TransportClient` 的工厂类。
- `TransportServer`: Netty 服务端实现。
- `buffer/ManagedBuffer`: 数据缓冲区抽象，定义了对文件、NIO ByteBuffer 和 Netty ByteBuf 的统一访问接口。
- `protocol/`: 定义了 Spark 网络协议的消息类型（如 `ChunkFetchRequest`, `RpcRequest`, `StreamResponse`）及其编解码器 (`MessageEncoder`, `MessageDecoder`)。
- `server/`: 服务端核心组件，包括 `RpcHandler`（处理 RPC 请求）和 `StreamManager`（管理数据流）。
- `client/`: 客户端核心组件，包括 `TransportResponseHandler`（处理服务端响应）。
- `util/`: 工具类，包括 `TransportConf`（配置）、`NettyUtils`（Netty 辅助工具）。

## 目录结构
```java
org.apache.spark.network/
├── TransportContext.java   # 核心上下文
├── TransportClient.java    # 客户端实现
├── TransportServer.java   # 服务端实现
├── client/                # 客户端相关类
├── server/                # 服务端相关类
├── buffer/                # 数据缓冲区抽象
│   ├── ManagedBuffer.java     # 抽象接口
│   ├── FileSegmentManagedBuffer.java # 文件缓冲区
│   └── NioManagedBuffer.java  # NIO 缓冲区
├── protocol/              # 协议消息和编解码
│   ├── Message.java           # 消息基类
│   ├── MessageEncoder.java    # 编码器
│   ├── MessageDecoder.java    # 解码器
│   └── ...                    # 各种请求/响应消息
├── crypto/                # 加密相关
├── sasl/                  # SASL 认证相关
├── ssl/                   # SSL 配置
└── util/                  # 工具类
```