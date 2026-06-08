# 指标源 (Metrics Sources)

此目录包含了 Spark 指标系统（Metrics System）中的内置数据源（Source）。“Source”负责从 Spark 的内部组件中收集特定类型的监控指标。

## 关键类 (Key Classes)

*   **`JvmSource`**: 收集 JVM 级别的指标，例如垃圾回收时间（GC time）、堆内存使用情况。
*   **`AccumulatorSource`**: 用于暴露 Spark 的累加器（Accumulators）值作为指标。
*   **`JVMCPUSource`**: 收集 JVM 进程使用的 CPU 时间指标。
