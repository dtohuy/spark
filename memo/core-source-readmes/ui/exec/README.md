# 执行器 UI (Executors UI)

此目录包含了 Spark Web UI 中专门用于展示所有 Executor 运行状态和资源消耗情况的页面。

## 关键类 (Key Classes)

*   **`ExecutorsTab`**: UI 中的 "Executors" 标签页。
*   **`ExecutorThreadDumpPage`**: 提供请求并展示特定 Executor 进程的 Java 线程转储（Thread Dump）的功能，对于调试死锁或卡住的任务极具价值。
*   **`ExecutorHeapHistogramPage`**: 展示特定 Executor 堆内存直方图（对象类名及对应实例大小）的页面。
