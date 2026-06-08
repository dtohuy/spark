# 随机数生成与采样 (Random Number Generation and Sampling)

此目录提供了一些高效且可分布式的伪随机数生成器以及数据抽样算法。

## 关键类 (Key Classes)

*   **`XORShiftRandom`**: 一个基于 XORShift 算法的高效随机数生成器。相比标准的 `java.util.Random`，它的执行速度更快。
*   **`RandomSampler` / `SamplingUtils`**: 实现了泊松抽样、伯努利抽样等概率分布抽样算法，主要用于 RDD 的 `sample` 和 `takeSample` 操作。
*   **`StratifiedSamplingUtils`**: 提供用于分层抽样（Stratified Sampling）的实用工具，用于 `sampleByKey` 等高级抽样操作。
