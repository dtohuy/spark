# RDD 工具 (RDD Utilities)

此目录包含与 RDD（弹性分布式数据集）操作相关的实用工具类。

## 关键类 (Key Classes)

*   **`PeriodicRDDCheckpointer`**: 这是一个用于自动管理 RDD 定期检查点（Checkpointing）的工具类。在大规模迭代算法（如机器学习、图计算）中，随着迭代次数的增加，RDD 的 lineage 会变得很长，导致元数据占用过多内存以及一旦出现故障时重计算代价巨大。这个类帮助周期性地对 RDD 进行 checkpoint，并在必要时清理旧的 checkpoint。
