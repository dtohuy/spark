# API Java (Java API 包装层)

此目录包含了提供给 Java 语言开发者的 Spark API 包装器。由于 Scala 和 Java 在某些语法特性（如闭包、泛型、元组）上的差异，这些类旨在为 Java 用户提供更友好、更符合 Java 习惯（idiomatic）的 API。

## 关键类 (Key Classes)

*   **`JavaRDD`**: 对 Scala 原生 `RDD` 的包装，提供了接收 Java 函数式接口（如 `Function`, `Function2`）作为参数的操作方法。
*   **`JavaPairRDD`**: 专门针对键值对（Key-Value）数据的 RDD 包装，将 Scala 中的 `Tuple2` 转换为 Java API 支持的形式，并提供了如 `reduceByKey`, `join` 等针对键值对的方法。
*   **`JavaHadoopRDD` / `JavaNewHadoopRDD`**: 对从 Hadoop 文件系统加载数据集（使用老版或新版 Hadoop API）所产生的特定 RDD 类型的 Java 包装。
*   **`JavaDoubleRDD`**: 专门对包含 `Double` 类型元素的 RDD 进行的包装，它提供了一些额外的统计函数，如求和、求平均值等。
