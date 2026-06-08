# Spark GraphX 详解

## 1. 主要功能 (Primary Functionality)
GraphX 是 Apache Spark 中用于图和图并行计算的 API。它扩展了 Spark RDD 抽象，引入了 Graph（图）的新抽象：带有附着于顶点和边的属性的有向多重图。GraphX 暴露了一组基本的操作符（如 subgraph、joinVertices、aggregateMessages 等），并包含了一个用于常见图算法（如 PageRank、连通组件）的优化过的 Pregel API 变体。

## 2. 核心概念 (Key Concepts)

*   **Vertex (顶点)**: 图的节点。在 GraphX 中，每个顶点都有一个唯一的 64 位长整型标识符（`VertexId`）以及与其关联的属性数据。
*   **Edge (边)**: 图中连接两个顶点的有向线段。每条边由源顶点 ID (`srcId`)、目标顶点 ID (`dstId`) 和与边关联的属性数据组成。
*   **EdgeTriplet (边三元组)**: 一个扩展的边视图，它不仅包含边的信息（源 ID、目标 ID、边属性），还包含了源顶点属性和目标顶点属性。这在需要同时访问边属性和相邻顶点属性的计算中非常有用。
*   **Pregel API**: 一种用于大规模图处理的块同步消息传递（Bulk Synchronous Message-Passing）模型。GraphX 实现了一个优化的 Pregel 变体，将消息发送计算因子化在边上，允许消息发送计算读取两个顶点的属性，并将消息约束在图的结构内。它由顶点程序 (`vprog`)、消息发送函数 (`sendMsg`) 和消息合并函数 (`mergeMsg`) 组成。

## 3. 核心类 (Key Classes)

*   **`org.apache.spark.graphx.Graph`**: 代表一个具有任意顶点和边属性的有向图的抽象类。它提供了访问和操作顶点、边及其底层结构的基本操作（如 `mapVertices`, `mapEdges`, `subgraph`, `aggregateMessages` 等）。
*   **`org.apache.spark.graphx.VertexRDD`**: 扩展自 `RDD[(VertexId, VD)]`，确保每个顶点只有一个条目，并对条目进行预索引以实现快速高效的 join 操作。它还存储了路由信息以便与 EdgeRDD 进行 join。
*   **`org.apache.spark.graphx.EdgeRDD`**: 扩展自 `RDD[Edge[ED]]`。在每个分区上以列式格式存储边以提高性能。它可以内部管理顶点的路由，提供边的三元组视图。
*   **`org.apache.spark.graphx.Edge`**: 代表图中单条有向边的样例类，包含源顶点 ID、目标顶点 ID 和边属性。
*   **`org.apache.spark.graphx.EdgeTriplet`**: 继承自 `Edge`，增加了 `srcAttr`（源顶点属性）和 `dstAttr`（目标顶点属性），表示边及其相邻顶点的完整上下文。
*   **`org.apache.spark.graphx.Pregel`**: 实现了 Pregel-like 迭代图计算抽象的单例对象，提供 `apply` 方法执行基于消息传递的图算法。
