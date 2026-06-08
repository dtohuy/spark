# org.apache.spark.streaming.dstream

此目录包含了 `DStream` (Discretized Stream) 的抽象及其各种操作（Transformations 和 Output Operations）的具体实现。DStream 是 Spark Streaming 中的基本抽象，代表一个连续的 RDD 序列。

## 核心组件
- `DStream`: 所有数据流的抽象基类。
- `InputDStream` / `ReceiverInputDStream`: 各种输入源的基类。
- 转换 DStream: 如 `MappedDStream`, `FilteredDStream`, `FlatMappedDStream`, `WindowedDStream` (用于窗口操作)。
- 状态 DStream: `StateDStream`, `MapWithStateDStream` (用于有状态计算)。
- 动作 DStream: `ForEachDStream` (输出操作)。
