# org.apache.spark.graphx.lib

基于 GraphX 核心和 Pregel API 实现的常用经典图算法库。

## 核心算法
- `PageRank`: 网页排名算法。
- `ConnectedComponents` / `StronglyConnectedComponents`: 连通图（弱连通/强连通分支）算法。
- `TriangleCount`: 三角形计数算法。
- `ShortestPaths`: 单源最短路径算法。
- `LabelPropagation`: 标签传播算法，用于社区发现。
- `SVDPlusPlus`: 基于图实现的 SVD++ 推荐算法。
