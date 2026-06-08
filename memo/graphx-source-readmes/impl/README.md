# org.apache.spark.graphx.impl

包含了 `Graph` 以及相关的 `RDD`（如 `VertexRDD`, `EdgeRDD`）的底层具体实现。图在分布式环境下的分区（Partitioning）策略及内部存储结构均在这里定义。

## 核心组件
- `GraphImpl`: `Graph` 接口的默认实现。
- `VertexRDDImpl`: `VertexRDD` 的具体实现，使用内部可更新结构优化。
- `EdgeRDDImpl`: `EdgeRDD` 的具体实现。
- `RoutingTablePartition`: 路由表分区，用于将顶点的变更广播给相关的边分区，这是 GraphX 性能优化的核心部分。
- 各种内部聚合器（Aggregator）和构建器（Builder）。
