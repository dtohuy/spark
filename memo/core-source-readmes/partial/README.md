# partial

**用途 (Purpose)**:
支持近似算法和边界估计。主要用于像 `RDD.countApprox` 这样的操作，可以在指定的时间内返回带有误差边界的部分计算结果。

**主要文件/类 (Key Files/Classes)**:
- `ApproximateEvaluator.scala`: 增量评估近似结果的接口。
- `BoundedDouble.scala`: 包含中心值及其置信区间的类。
- `CountEvaluator.scala` / `GroupedCountEvaluator.scala`: 用于统计数量的特定估算器。
