# Spark SQL 模块分析

## 目录结构概览
- `api`: SQL API 定义和文档生成脚本。
- `catalyst`: 核心的查询解析、优化和执行规划引擎。
- `connect`: Spark Connect 分布式客户端/服务器架构。
- `core`: 核心 SQL 执行逻辑、数据源和执行计划落地。
- `hive`: Hive 兼容支持，包括 Metastore 集成和 HiveQL 执行。
- `hive-thriftserver`: 基于 Hive 的 Thrift 服务器实现。
- `pipelines`: (推测为遗留或特定 Pipeline 相关，可能与结构化流 Pipeline 有关，需进一步确认，但通常在 ML 语境下更常见，此处可能指 Dataframe Pipeline 或遗留代码)。

---

## 1. `sql/api`
**主要功能**：定义 Spark SQL 的公开编程接口 (Public API)。
**关键内容**：
- 包含 `AnalysisBarrier` 等特征（Traits），用于标识公共 API。
- 负责生成 SQL 配置、函数和 API 的文档脚本 (`gen-sql-api-docs.py`, `gen-sql-config-docs.py`, `gen-sql-functions-docs.py`)。

## 2. `sql/catalyst`
**主要功能**：Catalyst 是 Spark SQL 的核心心脏，负责解析 SQL/Dataset 代码，构建抽象语法树 (AST)，进行语义分析，最终生成物理执行计划。它完全使用 Scala 开发，不依赖 Hive。
**关键子目录及功能**：
- **`analysis`**：**语义分析器**。负责解析 `UnresolvedLogicalPlan`，检查列名、数据类型是否匹配，解析表引用等，输出 `AnalyzedLogicalPlan`。
- **`parser`**：**SQL 语法解析器**。将 SQL 字符串解析为 `LogicalPlan`。内部依赖 `scala-parser-combinators`。
- **`expressions`**：**表达式定义**。包含 `ScalaUDF`、`Generator`（表生成函数，如 `explode`）以及各种内置表达式（`Add`, `LessThan`, `Cast` 等）的抽象基类和实现。
- **`trees`**：**树结构定义**。提供 `TreeNode[T]` 基类，所有 Catalyst 节点（LogicalPlan、SparkPlan、Expression）都继承自此，支持树形结构的遍历和转换。
- **`types`**：**数据类型系统**。定义 `DataType` 层级结构，如 `IntegerType`, `StringType`, `StructType`, `ArrayType`, `MapType` 等，并负责类型推导和强制转换。
- **`optimizer`**：**逻辑优化器**。对 `LogicalPlan` 应用大量规则（Rule），如 `ConstantFolding`（常量折叠）、`PredicatePushdown`（谓词下推）、`ColumnPruning`（列剪裁）、`NullPropagation`（空值传播）等。
- **`planning`**：**物理计划生成前的策略层**。如将 `LogicalPlan` 转换为实际物理执行算子 (Physical Operators) 的策略。
- **`plans`**：**逻辑计划定义**。包含 `LogicalPlan` 的各种变体，如 `Project`, `Filter`, `Join`, `Aggregate`, `Sample` 等。
- **`catalog`**：**目录和元数据接口**。定义 `Catalog` 抽象（如 `SessionCatalog`），用于管理表、数据库、函数等元数据。
- **`dsl`**：**领域特定语言**。提供一套 Scala 语法糖，用于在代码中通过隐式转换方便地构造 LogicalPlan（如 `df.filter($"age" > 5)`）。
- **`encoders`**：**Encoder 相关的表达式处理**。用于 `Dataset` 的序列化/反序列化（Kryo 或 Java）。
- **`rules`**：**规则引擎**。定义 `Rule[PlanType]` 抽象，是 Catalyst 优化和转换的核心驱动。
- **`util`**：**工具函数**。
- **`csv` / `json` / `xml`**：**内置数据格式解析器**。用于处理 CSV、JSON、XML 数据类型的逻辑计划节点。
- **`streaming`**：**流式查询相关的逻辑计划**（可能已在较新版本中移至 `sql/core/streaming` 或 `spark-streaming`）。

## 3. `sql/connect`
**主要功能**：实现 **Spark Connect** 客户端/服务器架构。这允许客户端（任何语言）通过 gRPC 协议连接到标准的 Spark Server，将 SQL 或 DataFrame 操作发送到远程集群执行，从而实现跨语言支持和更好的安全隔离。
**关键子目录及功能**：
- **`client`**：Spark Connect 的客户端实现。
- **`server`**：Spark Server 中处理 Connect 请求的服务端逻辑。
- **`common`**：客户端和服务器共享的 protobuf 定义和通用工具。
- **`shims`**：兼容不同 Spark 版本的适配层。
- **`bin`**：启动脚本（如 `start-connect-server.sh`）。
- **`docs`**：Connect 相关文档。

## 4. `sql/core`
**主要功能**：将 Catalyst 生成的物理计划 (Physical Plan) 真正落地执行，并提供面向用户的 DataFrame/Dataset API。它是 Spark SQL 对外交互的中心，包含了数据源 (Data Sources API)、执行节点 (execution commands) 以及 RDD 转化逻辑。
**关键子目录及功能**：
- **`api`**：DataFrame 和 Dataset 的公共 API 定义。
- **`execution`**：**物理执行引擎**。
    - `SparkPlan.scala`：物理计划算子的基类。
    - `QueryExecution.scala`：将 LogicalPlan 转化为 PhysicalPlan 并执行的主流程类。
    - `SparkStrategies.scala`：将 LogicalPlan 映射为 PhysicalPlan 的策略集合（如 `SparkStrategies`）。
    - `SparkOptimizer.scala`：物理层优化器（在生成物理计划后进行优化，如 `CollapseCodegenStages`）。
    - `joins/`：**Join 实现**。
        - `BroadcastHashJoinExec`：广播哈希连接。
        - `SortMergeJoinExec`：排序归并连接。
        - `ShuffledHashJoinExec`：广播哈希连接。
        - `BroadcastNestedLoopJoinExec`：广播嵌套循环连接。
    - `aggregate/`：**聚合实现**。
    - `exchange/`：**Shuffle 和 Broadcast 实现**。
    - `window/`：**窗口函数实现**。
    - `command/`：**SQL 命令执行**（如 `DescribeCommand`, `ShowTablesCommand`）。
    - `datasources/`：**内置数据源实现**。
    - `columnar`：列式存储执行支持。
    - `python`：PySpark 交互支持。
    - `r`：SparkR 交互支持。
- **`sources`**：**Data Source API (v1)**。定义 `BaseRelation`, `TableCatalog`, `CreatableRelationProvider` 等接口，允许第三方读写数据。
- **`streaming`**：**结构化流 (Structured Streaming) 核心**（虽然 `sql/catalyst/streaming` 可能包含计划层，但 `sql/core/streaming` 包含执行细节）。
- **`internal`**：`InternalSessionState` 等内部配置管理。
- **`util`**：工具类。
- **`catalog`**：`catalog` 包的实现入口，如 `CatalogImpl`。
- **`catalyst`**：`sql` 模块下对 `catalyst` 包的具体集成。
- **`test`**：`sql` 模块专有的测试工具和测试样例。
- **`jdbc`**：JDBC 数据源实现。
- **`avro`**：Avro 数据源实现。
- **`scripting`**：脚本转换（Scripting Transformation）支持。
- **`artifact`**：Spark Artifacts 管理（Artifacts API 允许用户代码添加 JARs 和 Python 包）。
- **`classic`**：经典 DataFrame API（非强类型 Dataset）的实现。
- **`class`：**Columnar 执行相关**。
- **`ui`**：Spark SQL UI 相关展示。

## 5. `sql/hive`
**主要功能**：提供与 Apache Hive 的深度兼容。主要是适配层，将 Hive 的 Metastore、SerDes (Serialization/Deserialization)、UDFs 和 HiveQL 解析器桥接到 Spark SQL。内部依赖 Hive 客户端库 (`hive-exec`, `hive-metastore`)。
**关键子目录及功能**：
- 集成 Hive Metastore (Hive 元数据存储)。
- 支持 Hive SerDe（如 `orc`, `parquet` 的 SerDes 实现，尽管 Spark 通常有自己的实现）。
- 执行 HiveQL 查询语句。
- **`compatibility`**：**兼容性层**，处理与 Hive 行为不一致的地方。

## 6. `sql/hive-thriftserver`
**主要功能**：实现 Hive Thrift Server (即 `hiveserver2`)。允许通过 JDBC/Beeline 客户端（如 Tableau, Superset, JDBC 应用）连接到 Spark 集群执行 SQL。底层基于 `sql/hive` 模块。
**关键内容**：
- `HiveThriftServer2`：Thrift 服务器的主入口。
- `HiveThriftServerWithSparkContext`：管理 SparkContext 和执行。
- 管理会话和执行状态。

## 7. `sql/pipelines`
**主要功能**：此目录结构较新/较轻，可能与 ML Pipelines (在 `mllib/` 中) 的未来集成或某种数据处理 Pipeline 抽象有关。在当前版本中，其作用可能尚在发展中或属于内部基础设施，需要结合 `pom.xml` 确认其具体是用于 **Structured Streaming** 还是 **ML Pipelines**，但从目录层级看，它属于 SQL，可能与 **DataFrame Pipelines** (如跨越多个 DataFrame 的转换序列) 或 **Structured Streaming** 的 `foreach` sink 机制相关。