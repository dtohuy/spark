# metrics

**用途 (Purpose)**:
实现 Spark 的度量系统，通过 Dropwizard Metrics 收集各种系统指标并导出到不同的后端（如 JMX, Graphite, Prometheus）。

**主要文件/类 (Key Files/Classes)**:
- `MetricsSystem.scala`: 核心度量系统，负责注册各种源 (Source) 并将其连接到相应的接收器 (Sink)。
- `sink/`: 各种监控后端的导出器实现。
- `source/`: 定义各种 Spark 组件的度量指标。
