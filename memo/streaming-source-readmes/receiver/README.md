# org.apache.spark.streaming.receiver

数据接收器模块，负责从外部数据源（如 Kafka, Flume, Socket）持续接收数据并存储到 Spark 的内存中以供后续处理。

## 核心组件
- `Receiver`: 所有自定义接收器的基类。用户继承此基类实现 `onStart` 和 `onStop`。
- `ReceiverSupervisor`: 管理 Receiver 生命周期、向 BlockManager 报告存储块的监督者。
- `BlockGenerator`: 负责将连续接收的数据流切分为多个 Block 的组件。
