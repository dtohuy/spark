# Spark SQL 模块文档总索引

本索引文件汇总了 Spark SQL 核心模块的源码结构文档。

## 1. Catalyst 模块 (sql/catalyst)
Catalyst 是 Spark SQL 的核心执行引擎，负责 SQL 的解析、优化和执行计划生成。
- **分析 (Analysis)**: [sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/analysis](./sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/analysis/README.md)
- **类型系统 (Types)**: [sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/types](./sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/types/README.md)
- **树结构 (Trees)**: [sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/trees](./sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/trees/README.md)
- **表达式 (Expressions)**: [sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/expressions](./sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/expressions/README.md)
- **规则 (Rules)**: [sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/rules](./sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/rules/README.md)
- **优化器 (Optimizer)**: [sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/optimizer](./sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/optimizer/README.md)
- **解析器 (Parser)**: [sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/parser](./sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/parser/README.md)
- **逻辑计划 (Plans)**: [sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/plans](./sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/plans/README.md)
- **规划 (Planning)**: [sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/planning](./sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/planning/README.md)
- **目录 (Catalog)**: [sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/catalog](./sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/catalog/README.md)
- **工具 (Util)**: [sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/util](./sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/util/README.md)
- **标准化 (Normalizer)**: [sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/normalizer](./sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/normalizer/README.md)
- **DSL**: [sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/dsl](./sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/dsl/README.md)
- **编码器 (Encoders)**: [sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/encoders](./sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/encoders/README.md)
- **流式 (Streaming)**: [sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/streaming](./sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/streaming/README.md)
- **JSON**: [sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/json](./sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/json/README.md)
- **CSV**: [sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/csv](./sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/csv/README.md)
- **XML**: [sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/xml](./sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/xml/README.md)

## 2. Execution 模块 (sql/core/src/main/scala/org/apache/spark/sql/execution)
Execution 负责具体的物理执行逻辑，包括内存管理、 shuffle 策略等。
- **数据源 (DataSources)**: [sql/core/src/main/scala/org/apache/spark/sql/execution/datasources](./sql/core/src/main/scala/org/apache/spark/sql/execution/datasources/README.md)
- **UI**: [sql/core/src/main/scala/org/apache/spark/sql/execution/ui](./sql/core/src/main/scala/org/apache/spark/sql/execution/ui/README.md)
- **列式存储 (Columnar)**: [sql/core/src/main/scala/org/apache/spark/sql/execution/columnar](./sql/core/src/main/scala/org/apache/spark/sql/execution/columnar/README.md)
- **重用 (Reuse)**: [sql/core/src/main/scala/org/apache/spark/sql/execution/reuse](./sql/core/src/main/scala/org/apache/spark/sql/execution/reuse/README.md)
- **交换 (Exchange)**: [sql/core/src/main/scala/org/apache/spark/sql/execution/exchange](./sql/core/src/main/scala/org/apache/spark/sql/execution/exchange/README.md)
- **动态剪裁 (DynamicPruning)**: [sql/core/src/main/scala/org/apache/spark/sql/execution/dynamicpruning](./sql/core/src/main/scala/org/apache/spark/sql/execution/dynamicpruning/README.md)
- **分析 (Analysis)**: [sql/core/src/main/scala/org/apache/spark/sql/execution/analysis](./sql/core/src/main/scala/org/apache/spark/sql/execution/analysis/README.md)
- **Python**: [sql/core/src/main/scala/org/apache/spark/sql/execution/python](./sql/core/src/main/scala/org/apache/spark/sql/execution/python/README.md)
- **命令 (Command)**: [sql/core/src/main/scala/org/apache/spark/sql/execution/command](./sql/core/src/main/scala/org/apache/spark/sql/execution/command/README.md)
- **分桶 (Bucketing)**: [sql/core/src/main/scala/org/apache/spark/sql/execution/bucketing](./sql/core/src/main/scala/org/apache/spark/sql/execution/bucketing/README.md)
- **指标 (Metric)**: [sql/core/src/main/scala/org/apache/spark/sql/execution/metric](./sql/core/src/main/scala/org/apache/spark/sql/execution/metric/README.md)
- **自适应查询执行 (AQE)**: [sql/core/src/main/scala/org/apache/spark/sql/execution/adaptive](./sql/core/src/main/scala/org/apache/spark/sql/execution/adaptive/README.md)
- **调试 (Debug)**: [sql/core/src/main/scala/org/apache/spark/sql/execution/debug](./sql/core/src/main/scala/org/apache/spark/sql/execution/debug/README.md)
- **聚合 (Aggregate)**: [sql/core/src/main/scala/org/apache/spark/sql/execution/aggregate](./sql/core/src/main/scala/org/apache/spark/sql/execution/aggregate/README.md)
- **R 语言**: [sql/core/src/main/scala/org/apache/spark/sql/execution/r](./sql/core/src/main/scala/org/apache/spark/sql/execution/r/README.md)
- **流式 (Streaming)**: [sql/core/src/main/scala/org/apache/spark/sql/execution/streaming](./sql/core/src/main/scala/org/apache/spark/sql/execution/streaming/README.md)
- **统计 (Stat)**: [sql/core/src/main/scala/org/apache/spark/sql/execution/stat](./sql/core/src/main/scala/org/apache/spark/sql/execution/stat/README.md)
- **窗口 (Window)**: [sql/core/src/main/scala/org/apache/spark/sql/execution/window](./sql/core/src/main/scala/org/apache/spark/sql/execution/window/README.md)
- **历史记录 (History)**: [sql/core/src/main/scala/org/apache/spark/sql/execution/history](./sql/core/src/main/scala/org/apache/spark/sql/execution/history/README.md)
- **连接 (Joins)**: [sql/core/src/main/scala/org/apache/spark/sql/execution/joins](./sql/core/src/main/scala/org/apache/spark/sql/execution/joins/README.md)
- **Arrow**: [sql/core/src/main/scala/org/apache/spark/sql/execution/arrow](./sql/core/src/main/scala/org/apache/spark/sql/execution/arrow/README.md)

## 3. Hive 模块 (sql/hive)
Hive 模块提供了与 Hive 生态系统的兼容性。
- **安全 (Security)**: [sql/hive/src/main/scala/org/apache/spark/sql/hive/security](./sql/hive/src/main/scala/org/apache/spark/sql/hive/security/README.md)
- **执行 (Execution)**: [sql/hive/src/main/scala/org/apache/spark/sql/hive/execution](./sql/hive/src/main/scala/org/apache/spark/sql/hive/execution/README.md)
- **ORC 格式**: [sql/hive/src/main/scala/org/apache/spark/sql/hive/orc](./sql/hive/src/main/scala/org/apache/spark/sql/hive/orc/README.md)
- **客户端 (Client)**: [sql/hive/src/main/scala/org/apache/spark/sql/hive/client](./sql/hive/src/main/scala/org/apache/spark/sql/hive/client/README.md)

## 4. Connect 模块 (sql/connect)
Connect 模块是 Spark 的新远程连接接口。
- **客户端 (Client)**: [sql/connect/client](./sql/connect/client/README.md)
- **服务端 (Server)**: [sql/connect/server](./sql/connect/server/README.md)
- **通用 (Common)**: [sql/connect/common](./sql/connect/common/README.md)
- **Shims**: [sql/connect/shims](./sql/connect/shims/README.md)
- **Bin**: [sql/connect/bin](./sql/connect/bin/README.md)
- **文档 (Docs)**: [sql/connect/docs](./sql/connect/docs/README.md)

---

This documentation was generated by recursively analyzing the Spark SQL module source tree.