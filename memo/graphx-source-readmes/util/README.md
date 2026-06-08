# org.apache.spark.graphx.util

图构建、操作相关的工具类，多用于生成测试用的随机图模型。

## 核心组件
- `GraphGenerators`: 提供静态方法来生成各种类型的随机图，如对数正态图 (`logNormalGraph`)、星型图 (`starGraph`) 等，用于基准测试和算法验证。
