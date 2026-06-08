# org.apache.spark.streaming.scheduler

调度模块，是 Spark Streaming 的"心脏"，负责基于时间触发器将流数据转换为一个个的 Spark 作业，并调度执行。

## 核心组件
- `JobScheduler`: 负责总体作业调度。
- `JobGenerator`: 核心组件，由定时器（Timer）驱动，定期为 DStreamGraph 生成新的批处理作业（Jobs）。
- `ReceiverTracker`: 管理和监控运行在 Executor 上的 Receiver。
- `RateController` / `ReceiverRateController`: 速率控制器，用于背压机制（Backpressure），动态调整数据摄取速率。
