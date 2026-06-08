# 指标输出槽 (Metrics Sinks)

此目录包含了 Spark 指标系统中用于将收集到的指标输出（导出）到外部系统的数据输出槽（Sink）的实现。

## 关键类 (Key Classes)

*   **`ConsoleSink`**: 将指标周期性地打印到控制台（主要用于调试）。
*   **`CsvSink`**: 将指标导出为 CSV 文件。
*   **`GraphiteSink` / `StatsdSink` / `JmxSink` / `Slf4jSink`**: 将指标数据分别发送到 Graphite 时序数据库、StatsD 守护进程、通过 JMX 暴露或输出到常规应用日志中。
*   **`PrometheusServlet` / `MetricsServlet`**: 提供 HTTP 端点，以便外部监控系统（如 Prometheus）可以拉取指标数据。
