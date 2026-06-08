# org.apache.spark.streaming.util

内部使用的工具类和数据结构。

## 核心组件
- `StateMap`: 用于存储和管理 `mapWithState` 算子产生的内部状态映射。
- `WriteAheadLog`: 预写日志接口和实现，用于提高 Receiver 接收数据的可靠性（防止数据在处理前丢失）。
- 定时器相关类 (`RecurringTimer`, `SystemClock`) 等。
