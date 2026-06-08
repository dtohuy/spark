# Apache Spark SQL 模块架构解析

Apache Spark SQL 是 Spark 最核心的模块之一，它提供了一个用于处理结构化数据的编程抽象（DataFrame 和 Dataset）以及 SQL 查询接口。其背后的核心引擎是 **Catalyst 优化器**，它是一个功能强大的可扩展查询优化器。

## 1. Spark SQL 模块整体架构

`sql/` 目录主要包含以下几个核心模块：

*   **`catalyst/`**: 核心优化引擎，处理 SQL 解析、计划生成与优化。
*   **`core/`**: DataFrame/Dataset API 的核心实现以及物理计划执行。
*   **`hive/`**: Hive Metastore 兼容性及 HiveQL 支持。
*   **`connect/`**: Spark Connect 的实现，支持通过 gRPC 远程交互。
*   **`api/`**: Spark SQL 的类型系统定义。

## 2. Catalyst 优化器详解

Catalyst 的核心流程分为四个阶段：

### 2.1 解析 (Parsing)
将 SQL 字符串转换为抽象语法树 (AST)。
*   **工具**: 使用 ANTLR4 进行语法和词法分析。
*   **文件**: `sql/catalyst/src/main/antlr4/org/apache/spark/sql/catalyst/parser/SqlBase.g4`
*   **转换**: AST 会被转换为 Catalyst 内部的 `LogicalPlan` 树，此时这些节点是“未解析的”(Unresolved)。

### 2.2 分析 (Analysis)
通过 Catalog（表元数据）解析未解析的逻辑计划。
*   **核心类**: `Analyzer.scala`
*   **职责**:
    *   **ResolveRelations**: 查找表是否存在。
    *   **ResolveReferences**: 解析列名和表达式。
    *   **ResolveSubquery**: 处理子查询。
*   **输出**: 解析后得到一个 **Resolved Logical Plan**。

### 2.3 优化 (Optimization)
应用大量的规则 (Rules) 对逻辑计划进行优化。
*   **核心类**: `Optimizer.scala`
*   **关键规则**:
    *   **PushDownPredicate**: 将 Filter 条件下推到数据源（Parquet 文件剪枝、数据库查询条件等）。
    *   **ColumnPruning**: 删除查询中不需要的列，避免读取无用数据。
    *   **CombineFilters**: 合并相邻的过滤条件。
    *   **NullPropagation**: 简化涉及 NULL 值的表达式。
*   **输出**: **Optimized Logical Plan**。

### 2.4 物理计划 (Physical Planning)
将逻辑计划转化为可执行的物理计划。
*   **核心类**: `SparkStrategies.scala`
*   **成本模型**: Spark 会生成多个候选物理计划，并使用基于成本估算 (Cost-Based Optimizer, CBO) 的方式来选择最优执行方案。
*   **关键选择**:
    *   **Join 策略选择**: BroadcastHashJoin (小表广播) vs. SortMergeJoin (大表排序合并)。
    *   **Aggregation 策略**: HashAggregate (内存聚合) vs. SortAggregate。
*   **输出**: **Physical Plan** (SparkPlan)。

## 3. Whole-Stage Codegen (钨丝计划)
在物理计划执行阶段，Spark 还会进行 **Whole-Stage Code Generation**，即通过 Janino 动态生成并编译 Java 代码，直接操作数据，从而极大提升 CPU 效率。
*   **核心类**: `WholeStageCodegenExec.scala`
*   **效果**: 显著减少虚拟函数调用开销和 CPU 缓存未命中。

## 总结
Spark SQL 通过 Catalyst 优化器实现了一套优雅的查询处理流程，从 SQL 解析到逻辑优化再到物理执行，每一步都为大规模数据分析提供了高效的抽象和实现。