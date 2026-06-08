# org.apache.spark.graphx

Spark GraphX 是一个基于 Spark 的图计算和图并行计算的 API。

## 核心接口和类
- `Graph`: 图的基本抽象，包含顶点集 (`VertexRDD`) 和边集 (`EdgeRDD`)。
- `Edge` / `EdgeContext` / `EdgeTriplet`: 边的基础数据结构以及包含顶点属性的边上下文。
- `GraphLoader`: 用于从文件中加载图。
- `GraphOps`: 包含了大量图的转换和聚合操作。
- `Pregel`: Pregel API 的实现，用于迭代图计算。

## 核心子包结构

*   [`impl/`](impl/README.md) - Graph 和 RDD (VertexRDD, EdgeRDD) 的底层实现和分区机制。
*   [`util/`](util/README.md) - 图构建与测试的辅助工具。
*   [`lib/`](lib/README.md) - 常用图算法库。
