# PySpark SQL 目录解析

`pyspark/sql` 目录包含了 Spark SQL 和 DataFrame API 的 Python 实现。这是目前 Spark 最主要和最广泛使用的 API。

## 主要目的
提供处理结构化数据的 API，允许用户以关系型查询或类似 Pandas DataFrame 的方式操作数据。它封装了 Spark Catalyst 优化器和 Tungsten 执行引擎的复杂性，为 Python 开发者提供了高效的数据处理能力。

## 核心类与文件
*   **`session.py` (SparkSession)**: Spark SQL 的切入点。它封装了 `SparkContext`，提供了创建 DataFrame、注册 UDF、读取数据、以及执行 SQL 查询的方法。在较新的 Spark 版本中，`SparkSession` 是推荐的入口。
*   **`dataframe.py` (DataFrame)**: 表示分布式数据集合，组织成命名列。概念上等同于关系型数据库中的表或 Pandas 的 DataFrame，但底层有丰富的优化机制。
*   **`column.py` (Column)**: 表示 DataFrame 中的列，支持多种列表达式和操作（如数学运算、逻辑判断）。
*   **`functions.py`**: 提供了一系列内置的 SQL 函数（如 `sum`, `count`, `window` 等），可以直接在 DataFrame 操作中使用。
*   **`types.py`**: 定义了 Spark SQL 的数据类型系统（如 `StringType`, `IntegerType`, `StructType` 等），用于 schema 定义。
*   **`catalog.py` (Catalog)**: 用于管理元数据（如数据库、表、函数）的接口。
*   **`readwriter.py` (DataFrameReader / DataFrameWriter)**: 提供用于从各种数据源（CSV, JSON, Parquet, JDBC等）加载数据和将数据保存到这些数据源的接口。
*   **`udf.py` / `udtf.py`**: 用户自定义函数 (UDF) 和 用户自定义表函数 (UDTF) 的注册与管理。
*   **`connect/` 目录**: 包含了 Spark Connect 的 Python 客户端实现，这是一种解耦的客户端-服务器架构，允许从任何地方连接到 Spark 集群。

## 与 JVM 的关系
与 Core 模块类似，PySpark SQL 也是一个围绕 JVM 中 Scala/Java 实现的 Wrapper：
1.  **DataFrame 作为 JVM DataFrame 的代理**: Python 中的 DataFrame 对象本身不存储数据。它内部持有 `org.apache.spark.sql.Dataset` 的 Java 对象引用。Python 端调用的 `select`, `filter` 等操作，都会翻译成对 Java 对象的相应调用。
2.  **Catalyst 优化器**: Python 代码构建的 DataFrame 操作逻辑最终会生成一个未解析的逻辑计划 (Unresolved Logical Plan) 在 JVM 端。Spark 的 Catalyst 优化器会在 JVM 中对这个计划进行解析、分析、优化，最终生成物理执行计划。
3.  **Arrow 优化 (PyArrow)**: 为了加速 Python 和 JVM 之间的数据传输（特别是在 Pandas UDF 和转换为/从 Pandas DataFrame 转换时），PySpark 强烈依赖 Apache Arrow 作为内存中的列式数据格式，避免了逐行序列化/反序列化的巨大开销。
4.  **UDF 执行**: 当执行 Python UDF 时，JVM 会提取需要的数据，序列化后发送给 Python worker，Python worker 执行完毕后将结果返回给 JVM。这个过程是性能瓶颈所在，因此推荐使用内置函数或 Pandas UDF。
