# org.apache.spark.ml.linalg

该目录（位于 `mllib-local` 模块）包含了机器学习核心的本地线性代数库。它独立于 Spark 的 RDD/DataFrame 体系，可以在没有 SparkContext 的本地环境中使用。

## 核心组件和类
- `Vector`: 向量的接口。
- `Vectors`: 用于创建向量的工厂方法，支持稠密向量 (`DenseVector`) 和稀疏向量 (`SparseVector`)。
- `Matrix`: 矩阵的接口。
- `Matrices`: 用于创建矩阵的工厂方法，支持稠密矩阵 (`DenseMatrix`) 和稀疏矩阵 (`SparseMatrix`)。
- `BLAS`: 提供本地的基础线性代数子程序（Basic Linear Algebra Subprograms）包装器，用于高效的向量和矩阵计算（如 `axpy`, `dot`, `gemm`），底层调用 netlib-java 实现硬件加速。
