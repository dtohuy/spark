# UI 作用域与图渲染 (UI Scope and Graph Rendering)

此目录包含与在 Web UI 中绘制 RDD  lineage 操作图（Operation Graph，即 DAG 图）相关的底层逻辑。

## 关键类 (Key Classes)

*   **`RDDOperationGraph`**: 将 RDD 的依赖关系（lineage）和阶段（Stages）信息转化为可以在网页前端展示的有向无环图（DAG）结构。它处理作用域（scopes，比如某个算子内部包含了多个 RDD），从而在 UI 上生成层级化的、可折叠的 DAG 可视化节点。
