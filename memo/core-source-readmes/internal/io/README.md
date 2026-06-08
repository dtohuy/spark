# 内部 IO 工具 (Internal IO Utilities)

此目录包含 Spark 在内部处理分布式文件读写（特别是与 Hadoop 文件系统交互时）所使用的输入输出协议和组件，重点在于处理任务输出的提交机制（Commit Protocol）。

## 关键类 (Key Classes)

*   **`FileCommitProtocol`**: 定义了任务如何安全地将输出数据写入目标目录的协议接口。在分布式环境中，多个任务可能同时失败和重试，提交协议用于确保不会出现部分输出或数据损坏。
*   **`HadoopMapReduceCommitProtocol`**: Spark 基于 Hadoop 较新的 `MapReduce` API 实现的文件提交协议，利用 Hadoop 的 `OutputCommitter` 来处理数据的可见性和最终提交。
*   **`SparkHadoopWriter`**: 提供写入 Hadoop 文件格式的底层实现逻辑。
