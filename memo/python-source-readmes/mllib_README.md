# PySpark MLlib 目录解析

`pyspark/mllib` 目录是 Spark 的经典机器学习库，基于 RDD API。

## 主要目的
提供基础的机器学习算法和数据处理工具。它是 `pyspark.ml` (DataFrame-based API) 的前身和基础。虽然在新项目中推荐使用 `pyspark.ml`，但 `mllib` 仍然被维护，用于向后兼容和处理大规模的基础统计任务。

## 核心类与文件
*   **`classification.py`** / **`regression.py`** / **`clustering.py`**: 基于 RDD 的算法实现。
*   **`feature.py`**: RDD 风格的特征处理。
*   **`linalg/`**: 本地线性代数操作，特别是与 Spark 的分布式向量和矩阵 `linalg` 包的交互。
*   **`stat/`**: 统计工具，如 `Statistics` 类。

## 与 JVM 的关系
类似于 `core` 中的 RDD，它直接对应 `org.apache.spark.mllib` 包。
1.  **RDD 依赖**: 所有操作都基于 `pyspark.core.RDD` 进行。
2.  **分布式计算**: 复杂的数学计算和迭代优化逻辑在 JVM 上执行。

## 与 ML 的区别
`mllib` 基于 RDD，而 `ml` 基于 DataFrame (Dataset)。DataFrame API (`ml`) 提供了更好的 API 抽象、DataFrame 工具整合和性能优化。通常在新项目中使用 `ml`。

cat << 'EOF' > /Users/kiya/Documents/Workstation/open-source/spark/memo/python-source-readmes/streaming_README.md
# PySpark Streaming 目录解析

`pyspark/streaming` 目录实现了 Spark Streaming 的 Python 接口，也称为离散化流 (DStream) API。

## 主要目的
允许处理实时数据流。它是 Spark 生态系统中处理实时数据的基础组件，虽然现在有了更先进的 Structured Streaming，但在很多遗留系统中仍然扮演着重要角色。

## 核心类与文件
*   **`context.py` (StreamingContext)**: 流式应用的入口点，类似于批处理的 SparkContext。
*   **`dstream.py` (DStream)**: 离散化流，代表了连续时间序列上的数据流。
*   **`kinesis.py`**: Kinesis 集成。
*   **`listener.py`**: 事件监听器。

## 与 JVM 的关系
对应 `org.apache.spark.streaming` 包。
1.  **时间切片**: Streaming 的核心概念是将流数据切割成批（微批），这部分逻辑在 JVM 的 `DStreamGraph` 中管理。
2.  **Python API 封装**: Python 端提供的 `DStream.map` 等方法，最终会调用 JVM 端对应的方法。

cat << 'EOF' > /Users/kiya/Documents/Workstation/open-source/spark/memo/python-source-readmes/errors_README.md
# PySpark Errors 目录解析

`pyspark/errors` 目录定义了 PySpark 的异常和错误处理机制。

## 主要目的
提供清晰的错误信息，帮助开发者定位和解决问题。它标准化了 PySpark 的异常抛出和管理。

## 核心类与文件
*   **`exceptions/`**: 定义了各种特定的 PySpark 异常类，如 `PySparkException`, `PySparkRuntimeError` 等。
*   **`error_classes.py`**: 管理和定义了 PySpark 使用的所有错误类型和消息模板。
*   **`error-conditions.json`**: 配置或数据文件，定义了错误条件。
*   **`utils.py`**: 错误处理和转译的工具。

## 与 JVM 的关系
PySpark 经常需要将 JVM 端的异常捕获并转换为 Python 端的异常。
1.  **错误转换**: `exceptions/` 下的类可能提供了用于接收和转译 `java.lang.Exception` 的机制。
2.  **文档生成**: `errors_doc_gen.py` 可能用于生成错误文档。

cat << 'EOF' > /Users/kiya/Documents/Workstation/open-source/spark/memo/python-source-readmes/resource_README.md
# PySpark Resource 目录解析

`pyspark/resource` 目录用于管理计算资源信息，如 GPU、FPGA 等。

## 主要目的
提供 API 以发现和请求集群上的特殊计算资源，特别是用于支持如深度学习等需要特定硬件的工作负载。

## 核心类与文件
*   **`information.py` (ResourceInformation)**: 封装了资源类型和地址信息。
*   **`profile.py`**: 资源剖析工具。
*   **`requests.py`**: 资源请求工具。
*   **`tests/`**: 相关测试。

## 与 JVM 的关系
对应 JVM 中的 `org.apache.spark.resource` 包。
1.  **资源发现**: Python API 通过调用 JVM 的资源管理组件来获取节点上的资源分配信息。

cat << 'EOF' > /Users/kiya/Documents/Workstation/open-source/spark/memo/python-source-readmes/logger_README.md
# PySpark Logger 目录解析

`pyspark/logger` 目录提供了 PySpark 内部的日志记录功能。

## 主要目的
帮助开发者和高级用户监控 Spark 应用程序的行为和性能。

## 核心类与文件
*   **`logger.py`**: 主要的日志记录器实现。

cat << 'EOF' > /Users/kiya/Documents/Workstation/open-source/spark/memo/python-source-readmes/testing_README.md
# PySpark Testing 目录解析

`pyspark/testing` 目录提供了一套用于编写 PySpark 测试的工具和共享测试夹具 (fixtures)。

## 主要目的
标准化 PySpark 项目的测试编写方式，提供便捷的 Spark Session 和环境初始化工具。

## 核心类与文件
*   **`connectutils.py`**: 用于 Spark Connect 的测试工具。
*   **`mlutils.py`** / **`mllibutils.py`**: ML 和 MLlib 的测试工具。
*   **`pandasutils.py`**: Pandas 兼容性测试工具。
*   **`sqlutils.py`**: SQL 测试工具。
*   **`streamingutils.py`**: Streaming 测试工具。
*   **`objects.py`**: 共享的测试对象。
*   **`utils.py`**: 通用的测试辅助函数。

## 与 JVM 的关系
Testing 模块主要服务于 Python 测试，但经常需要确保 JVM 端的上下文（如 SparkContext）被正确初始化和清理。
