# 火焰图 UI (Flamegraph UI)

此目录包含了在 Spark Web UI 中支持生成和渲染火焰图（Flamegraph）相关的数据结构支持。火焰图是一种直观展示 CPU 耗时或方法调用堆栈的可视化工具。

## 关键类 (Key Classes)

*   **`FlamegraphNode`**: 代表火焰图数据树中的一个节点结构，用于封装从 Executor 采样的堆栈跟踪数据，以便前端 JavaScript 库（如 d3-flame-graph）进行渲染。
