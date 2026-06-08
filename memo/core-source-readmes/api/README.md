# api

**用途 (Purpose)**:
提供与其他编程语言（如 Java, Python, R）进行互操作的 API 和桥接代码。它使得非 Scala 语言能够调用 Spark 的核心功能。

**主要文件/类 (Key Files/Classes)**:
- `java/`: 包含 Java API 的实现（如 `JavaSparkContext`, `JavaRDD`）。
- `python/`: 包含支持 PySpark 的相关代码和通信管道（如 `PythonRDD`, `PythonRunner`）。
- `r/`: 包含支持 SparkR 的代码（如 `RRDD`）。
