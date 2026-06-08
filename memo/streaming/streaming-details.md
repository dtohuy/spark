# Spark Streaming (DStream API) 详解

## 1. 主要功能 (Primary Functionality)
Spark Streaming 是 Apache Spark 的核心扩展，用于处理实时数据流。它提供了可扩展的、高吞吐量的、容错的流处理能力。数据可以从多种来源摄取（如 Kafka、TCP 套接字等），然后使用复杂的算法（如 map、reduce、join 和 window）进行处理。处理后的数据可以推送到文件系统、数据库和实时仪表板。

## 2. 核心概念 (Key Concepts)

*   **DStream (Discretized Stream)**: 离散化数据流，是 Spark Streaming 中最基本的抽象。它代表一个连续的数据流，无论是从数据源接收到的输入数据流，还是通过对输入流应用转换操作生成的处理后数据流。在内部，DStream 表示为一系列连续的 RDD（弹性分布式数据集）。DStream 中的每个 RDD 包含特定时间间隔内的数据。
*   **Receiver (接收器)**: Receiver 是在 Worker 节点上运行的对象，负责从外部源（如网络套接字、消息队列等）接收数据并将其存储在 Spark 的内存中以供处理。接收到的数据被聚合成块（blocks）并定期生成 RDD。
*   **Checkpointing (检查点)**: 由于流应用程序需要 24/7 全天候运行，因此必须能够从非应用程序相关的故障（例如，系统故障、JVM 崩溃等）中恢复。Spark Streaming 会定期将元数据和中间状态数据（例如，窗口操作的状态）保存到可靠的存储（如 HDFS）中，以便在发生故障时能够恢复流计算的状态和数据，实现容错机制。

## 3. 核心类 (Key Classes)

*   **`org.apache.spark.streaming.dstream.DStream`**: 所有 DStream 的抽象基类。它定义了 DStream 的基本属性（依赖的父 DStream、生成 RDD 的时间间隔、在每个时间间隔生成 RDD 的计算函数）以及可用的转换操作（如 `map`, `filter`, `window`, `reduceByKeyAndWindow` 等）。
*   **`org.apache.spark.streaming.receiver.Receiver`**: 自定义接收器的抽象基类。开发者可以通过继承此类并实现 `onStart()` 和 `onStop()` 方法来创建自定义的数据源接收器。
*   **`org.apache.spark.streaming.StreamingContext`** (虽然未完全读取，但根据上下文可知其重要性): Spark Streaming 应用程序的主入口点。用于创建输入 DStream，启动和停止计算过程。
*   **`org.apache.spark.streaming.Checkpoint`** 及相关类 (`CheckpointWriter`, `CheckpointReader`): 处理检查点机制的序列化、反序列化以及将检查点数据写入和读取可靠存储系统的逻辑。
