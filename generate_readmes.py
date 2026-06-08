import os

BASE_DIR = "/Users/kiya/Documents/Workstation/open-source/spark"
TARGET_BASE = os.path.join(BASE_DIR, "memo", "sql-source-readmes")

directories_to_scan = [
    "sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst",
    "sql/core/src/main/scala/org/apache/spark/sql/execution",
    "sql/hive/src/main/scala/org/apache/spark/sql/hive",
    "sql/connect"
]

content_map = {
    # Catalyst
    "analysis": {
        "title": "Catalyst Analysis (分析器)",
        "desc": "本目录包含了 Spark SQL Catalyst 优化器的分析阶段实现，主要职责是将未解析的逻辑计划 (Unresolved Logical Plan) 转换为解析后的逻辑计划 (Resolved Logical Plan)。它依赖元数据 (Catalog) 绑定表和列的引用，并对表达式、类型进行检查和强制转换。",
        "files": ["Analyzer.scala", "CheckAnalysis.scala", "FunctionRegistry.scala", "TypeCoercion.scala", "ResolveHints.scala"]
    },
    "catalog": {
        "title": "Catalyst Catalog (目录管理)",
        "desc": "包含管理数据库、表、视图、分区和函数的系统目录相关接口和实现。它处理与外部系统（如 Hive Metastore）交互的元数据抽象接口。",
        "files": ["SessionCatalog.scala", "ExternalCatalog.scala", "Catalog.scala", "FunctionRegistry.scala"]
    },
    "csv": {
        "title": "CSV 解析支持",
        "desc": "包含 CSV 格式数据的推断、解析和生成代码，作为 Spark SQL 对 CSV 原生支持的基础逻辑。",
        "files": ["CSVOptions.scala", "CSVExprUtils.scala"]
    },
    "dsl": {
        "title": "Catalyst DSL (领域特定语言)",
        "desc": "提供用于在 Scala 中快速构建和表示逻辑计划和表达式的 DSL 语法，通常用于单元测试中快速搭建查询树。",
        "files": ["package.scala"]
    },
    "encoders": {
        "title": "Encoders (编码器)",
        "desc": "包含 Spark SQL 的 Encoder 框架的实现，用于在 JVM 强类型对象（如 case class, JavaBean）和 Catalyst 内部二进制格式（InternalRow）之间进行高效的序列化和反序列化。",
        "files": ["ExpressionEncoder.scala", "RowEncoder.scala", "AgnosticEncoder.scala"]
    },
    "expressions": {
        "title": "Catalyst Expressions (表达式)",
        "desc": "包含 Spark SQL 支持的各种表达式定义。包括算术运算、逻辑判断、字符串操作、日期时间处理、复杂类型处理以及各种聚合函数的具体实现。",
        "files": ["Expression.scala", "Cast.scala", "aggregate/AggregateFunction.scala", "datetimeExpressions.scala", "stringExpressions.scala", "mathExpressions.scala"]
    },
    "json": {
        "title": "JSON 解析支持",
        "desc": "处理 JSON 格式数据的推断和解析代码，支持从 JSON 字符串中提取 Spark SQL 结构化数据。",
        "files": ["JSONOptions.scala", "JsonInferSchema.scala"]
    },
    "normalizer": {
        "title": "Normalizer (计划标准化)",
        "desc": "包含用于查询计划标准化的规则和逻辑，通常用于规范化相同语义的不同表达式以提高缓存匹配率。",
        "files": ["ReuseExchangeAndSubquery.scala"]
    },
    "optimizer": {
        "title": "Catalyst Optimizer (优化器)",
        "desc": "包含基于规则 (Rule-Based) 的优化器核心实现。负责对解析后的逻辑计划进行启发式优化，包括谓词下推、列裁剪、常量折叠、Join 重排序等操作，以生成更加高效的优化版逻辑计划。",
        "files": ["Optimizer.scala", "rules.scala", "EliminateOuterJoin.scala", "PushDownPredicates.scala", "ColumnPruning.scala"]
    },
    "parser": {
        "title": "Catalyst Parser (解析器)",
        "desc": "基于 ANTLR4 实现的 SQL 语法解析器。负责将 SQL 纯文本解析转换成未解析的逻辑计划树 (Unresolved Logical Plan) 和表达式树。",
        "files": ["AstBuilder.scala", "CatalystSqlParser.scala", "ParseDriver.scala"]
    },
    "planning": {
        "title": "Catalyst Planning (查询规划抽象)",
        "desc": "提供从逻辑计划向物理计划转换的通用框架和基础抽象，如 QueryPlanner 的基本接口定义。",
        "files": ["QueryPlanner.scala", "GenericStrategy.scala"]
    },
    "plans": {
        "title": "Catalyst Plans (查询计划抽象)",
        "desc": "包含查询计划的基础节点定义，分为逻辑计划 (logical) 和物理计划 (physical) 的抽象基类，如 LogicalPlan。描述了各种关系代数算子。",
        "files": ["logical/LogicalPlan.scala", "logical/basicLogicalOperators.scala", "physical/PhysicalPlan.scala", "physical/partitioning.scala"]
    },
    "rules": {
        "title": "Catalyst Rules (规则执行引擎)",
        "desc": "提供 Catalyst 的规则转换引擎基础框架。包含 RuleExecutor 和 Rule，负责通过树遍历将一系列转换规则分批应用到树结构上，直至达到定点（固定不再变化）。",
        "files": ["RuleExecutor.scala", "Rule.scala"]
    },
    "streaming": {
        "title": "Catalyst Streaming (流处理计划分析)",
        "desc": "包含结构化流 (Structured Streaming) 特有的逻辑计划节点（如 StreamingRelation）及其分析器支持逻辑。",
        "files": ["StreamingRelation.scala", "InternalOutputModes.scala"]
    },
    "trees": {
        "title": "Catalyst Trees (树形结构基础)",
        "desc": "提供 Catalyst 中所有语法树（表达式、计划）的抽象基类 TreeNode，实现了深度优先/广度优先遍历方法和基于模式匹配的树转换方法 (transform 等)。",
        "files": ["TreeNode.scala", "CurrentOrigin.scala"]
    },
    "types": {
        "title": "Catalyst Types (数据类型)",
        "desc": "定义了 Spark SQL 系统中支持的所有数据类型 DataType。包括基本数据类型（如 IntegerType, StringType）和复杂数据类型（如 StructType, ArrayType, MapType）。",
        "files": ["DataType.scala", "StructType.scala", "StringType.scala", "AbstractDataType.scala"]
    },
    "util": {
        "title": "Catalyst Utilities (工具类)",
        "desc": "包含 Catalyst 模块中广泛使用的各类工具类和通用辅助方法，例如时间戳格式化、间隔处理等。",
        "files": ["DateTimeUtils.scala", "IntervalUtils.scala", "TypeUtils.scala"]
    },
    "xml": {
        "title": "XML 解析支持",
        "desc": "提供对 XML 数据源的模式推断、数据提取和解析支持的基础实现。",
        "files": ["XmlOptions.scala", "XmlInferSchema.scala"]
    },

    # Core/Execution
    "adaptive": {
        "title": "Adaptive Query Execution (AQE, 自适应查询执行)",
        "desc": "包含 Spark 3.0 引入的自适应查询执行引擎。能够在运行期收集阶段性统计信息并动态调整后续执行计划，包括动态合并 Shuffle 分区、动态切换 Join 策略（如将 SortMergeJoin 转为 BroadcastJoin）和动态优化数据倾斜 (Skew Join)。",
        "files": ["AdaptiveSparkPlanExec.scala", "OptimizeSkewedJoin.scala", "CoalesceShufflePartitions.scala", "DynamicJoinSelection.scala"]
    },
    "aggregate": {
        "title": "Execution Aggregate (聚合算子)",
        "desc": "包含聚合操作相关的各种物理执行节点，主要包括 HashAggregateExec (基于哈希的聚合)、SortAggregateExec (基于排序的聚合) 和 ObjectHashAggregateExec。",
        "files": ["HashAggregateExec.scala", "SortAggregateExec.scala", "ObjectHashAggregateExec.scala", "AggregationIterator.scala"]
    },
    "analysis": {
        "title": "Execution Analysis (物理计划检查)",
        "desc": "包含在查询计划执行阶段特定的规则检查，例如检测计划中是否有不受支持的算子组合。",
        "files": ["DetectAmbiguousSelfJoin.scala"]
    },
    "arrow": {
        "title": "Arrow 支持",
        "desc": "包含用于提供 Apache Arrow 与 Spark SQL 内部数据格式（ColumnarBatch）相互转换的能力，极大地提升了 PySpark 和 SparkR 交互时的序列化效率。",
        "files": ["ArrowConverters.scala", "ArrowEvalPythonExec.scala"]
    },
    "bucketing": {
        "title": "Bucketing (分桶支持)",
        "desc": "支持针对写入数据进行按指定列分桶的物理执行和分区优化逻辑。",
        "files": ["DisableUnnecessaryBucketedScan.scala"]
    },
    "columnar": {
        "title": "Columnar (列式处理)",
        "desc": "包含列式执行相关的转换物理节点，如 RowToColumnarExec 和 ColumnarToRowExec。它实现了从行存转到列式批处理 (ColumnarBatch) 运算的桥接。",
        "files": ["RowToColumnarExec.scala", "ColumnarToRowExec.scala", "InMemoryTableScanExec.scala"]
    },
    "command": {
        "title": "Execution Command (命令执行)",
        "desc": "包含各类数据定义语言 (DDL) 及其它控制命令的物理执行逻辑。诸如表创建、表删除、缓存表、清除缓存、管理数据库等。",
        "files": ["DataWritingCommandExec.scala", "CreateDataSourceTableCommand.scala", "CacheTableCommand.scala", "SetCommand.scala"]
    },
    "datasources": {
        "title": "Data Sources (数据源执行)",
        "desc": "包含 DataSource V1 和 V2 相关的物理执行逻辑。涵盖各类文件系统格式 (Parquet, ORC, JSON, CSV) 的扫描节点 (如 FileSourceScanExec) 和数据插入写出的执行。",
        "files": ["FileSourceScanExec.scala", "v2/BatchScanExec.scala", "InsertIntoHadoopFsRelationCommand.scala", "SaveIntoDataSourceCommand.scala"]
    },
    "debug": {
        "title": "Execution Debug (调试工具)",
        "desc": "包含针对物理执行计划和数据流的调试工具。通常用于打印详细的执行数据特征、基准测试辅助等。",
        "files": ["DebugExec.scala"]
    },
    "dynamicpruning": {
        "title": "Dynamic Partition Pruning (动态分区裁剪)",
        "desc": "实现动态分区裁剪 (DPP) 的物理执行支持逻辑。DPP 能在执行时利用维度表的过滤条件来裁剪事实表的分区，从而减少不必要的数据扫描。",
        "files": ["PartitionPruning.scala", "CleanupDynamicPruningFilters.scala"]
    },
    "exchange": {
        "title": "Execution Exchange (数据交换/Shuffle)",
        "desc": "包含与数据重分区 (Shuffle) 和广播操作相关的核心物理节点：ShuffleExchangeExec 和 BroadcastExchangeExec，实现跨节点的数据分发与交换。",
        "files": ["ShuffleExchangeExec.scala", "BroadcastExchangeExec.scala", "EnsureRequirements.scala"]
    },
    "history": {
        "title": "SQL History (历史事件重放)",
        "desc": "负责为 Spark SQL UI 提供执行事件日志的记录与解析服务。包含各种 SQLExecution 相关的 Listener 解析逻辑。",
        "files": ["SQLHistoryListener.scala"]
    },
    "joins": {
        "title": "Execution Joins (连接操作)",
        "desc": "包含所有支持的 Join 物理执行算法，包括 BroadcastHashJoinExec (广播哈希), SortMergeJoinExec (排序归并), ShuffledHashJoinExec (混洗哈希), BroadcastNestedLoopJoinExec 等。",
        "files": ["BroadcastHashJoinExec.scala", "SortMergeJoinExec.scala", "ShuffledHashJoinExec.scala", "BroadcastNestedLoopJoinExec.scala", "SymmetricHashJoinExec.scala"]
    },
    "metric": {
        "title": "Execution Metric (度量指标)",
        "desc": "包含 SQL 物理操作特有的度量指标管理（SQLMetrics）。记录执行时长、处理行数、Shuffle 字节数等，并在 Spark UI 的 SQL 页面进行可视化渲染展示。",
        "files": ["SQLMetrics.scala", "CustomMetrics.scala"]
    },
    "python": {
        "title": "Python Execution (Python 算子)",
        "desc": "负责实现执行 Python UDF / Pandas UDF 相关的物理执行算子。它管理并启动 Python Worker，通过 socket 传递 Arrow 格式或 Pickle 数据。",
        "files": ["ArrowEvalPythonExec.scala", "AggregateInPandasExec.scala", "MapInPandasExec.scala", "WindowInPandasExec.scala"]
    },
    "r": {
        "title": "R Execution (R 语言算子)",
        "desc": "包含 SparkR UDF 执行的相关物理节点实现，类似于 python 模块的角色。",
        "files": ["MapPartitionsRWrapper.scala"]
    },
    "reuse": {
        "title": "Reuse (算子重用)",
        "desc": "负责在整个物理查询计划树中寻找相同的子查询或 Exchange 节点，进行结果重用 (ReuseExchange / ReuseSubquery)，避免重复计算。",
        "files": ["ReuseExchangeAndSubquery.scala"]
    },
    "stat": {
        "title": "Execution Stat (统计计算)",
        "desc": "包含列的统计信息计算任务和一些统计相关功能的实现代码，用于收集并更新表级及列级的统计信息。",
        "files": ["StatFunctions.scala"]
    },
    "streaming": {
        "title": "Execution Streaming (流执行引擎)",
        "desc": "Structured Streaming 的执行物理核心。包含处理无界数据的微批次引擎 (MicroBatchExecution)、连续处理引擎 (ContinuousExecution) 以及管理状态后端的物理节点 (StateStoreSaveExec)。",
        "files": ["MicroBatchExecution.scala", "ContinuousExecution.scala", "StateStoreSaveExec.scala", "StateStoreRestoreExec.scala", "StreamExecution.scala"]
    },
    "ui": {
        "title": "Execution UI (SQL 界面)",
        "desc": "实现 Spark 监控界面中的 'SQL / DataFrame' 选项卡。它负责将物理执行计划 (SparkPlan) 渲染为带有指标的 DAG 可视化图表。",
        "files": ["SQLAppStatusListener.scala", "SparkPlanGraph.scala", "SQLTab.scala"]
    },
    "window": {
        "title": "Execution Window (窗口算子)",
        "desc": "包含分析型窗口函数（Window Functions）的物理执行节点，主要是 WindowExec。负责排序分组后的流式数据窗口帧计算和聚合运算。",
        "files": ["WindowExec.scala", "WindowFunctionFrame.scala"]
    },

    # Hive
    "client": {
        "title": "Hive Client (客户端)",
        "desc": "为了兼容不同版本的 Hive Metastore，本模块使用了独立类加载器 (IsolatedClassLoader) 对不同版本的 Hive jar 进行隔离，并封装了对 HMS 的调用抽象 HiveClient。",
        "files": ["HiveClient.scala", "HiveClientImpl.scala", "IsolatedClientLoader.scala"]
    },
    "execution": {
        "title": "Hive Execution (执行逻辑)",
        "desc": "包含与 Hive 紧密相关的特定物理执行计划和命令，例如专用于写数据到 Hive 表的 InsertIntoHiveTable，以及创建/修改 Hive 表元数据的具体执行脚本。",
        "files": ["InsertIntoHiveTable.scala", "HiveTableScanExec.scala", "CreateHiveTableAsSelectCommand.scala"]
    },
    "orc": {
        "title": "Hive ORC (格式兼容)",
        "desc": "主要存放基于 Hive SerDe 的遗留 ORC 数据格式解析支持代码。大部分原生 ORC 的优化支持在 core/datasources 中实现，这里主要是保证向下兼容的兜底逻辑。",
        "files": ["OrcFileFormat.scala"]
    },
    "security": {
        "title": "Hive Security (安全支持)",
        "desc": "包含在 Kerberos 等安全集群环境下运行时，获取和管理 Hive Delegation Token 的支持代码。",
        "files": ["HiveDelegationTokenProvider.scala"]
    },

    # Connect
    "bin": {
        "title": "Connect Binaries",
        "desc": "包含启动、管理或测试 Spark Connect 服务所需的 shell/python 脚本。",
        "files": []
    },
    "client": {
        "title": "Connect Client (客户端实现)",
        "desc": "包含了 Spark Connect 架构中的客户端部分（以 Scala 为主）。实现了 Dataset/DataFrame 接口封装，客户端的 SparkSession 创建逻辑，以及将本地操作转换为基于 Protobuf 定义的请求以发送到后端的实现层。",
        "files": ["SparkSession.scala", "Dataset.scala", "SparkConnectClient.scala"]
    },
    "common": {
        "title": "Connect Common (公共组件)",
        "desc": "存放 Spark Connect Client 和 Server 端共享的基础数据结构、配置项定义以及 gRPC 相关常量封装等通用代码。",
        "files": ["config.scala"]
    },
    "docs": {
        "title": "Connect Documentation",
        "desc": "存放与 Spark Connect 服务相关的系统设计、使用指南和开发文档。",
        "files": ["README.md"]
    },
    "server": {
        "title": "Connect Server (服务端实现)",
        "desc": "Spark Connect 架构的 Server 端实现。负责启动 gRPC 服务监听客户端请求，并执行请求解析（将 Proto 请求转换为 Catalyst Plan）、执行作业提交，并以流式/分批方式返回运算结果给客户端。",
        "files": ["SparkConnectService.scala", "SparkConnectPlanner.scala", "ExecutePlanResponseSender.scala", "SessionHolder.scala"]
    },
    "shims": {
        "title": "Connect Shims (兼容层)",
        "desc": "包含应对底层依赖或协议变动的垫片 (Shim) 层代码，以保证 Spark Connect 功能可以在微小差异的版本迭代中保持稳定的 API 对接与功能隔离。",
        "files": ["SparkConnectShims.scala"]
    }
}

# Ensure TARGET_BASE exists
os.makedirs(TARGET_BASE, exist_ok=True)

import shutil

def process_directory(relative_path):
    full_path = os.path.join(BASE_DIR, relative_path)
    if not os.path.exists(full_path):
        print(f"Warning: Path not found {full_path}")
        return

    # List subdirectories
    subdirs = [d for d in os.listdir(full_path) if os.path.isdir(os.path.join(full_path, d))]
    
    for subdir in subdirs:
        # We need to create corresponding directory in memo
        target_dir = os.path.join(TARGET_BASE, relative_path, subdir)
        os.makedirs(target_dir, exist_ok=True)
        
        info = content_map.get(subdir, {
            "title": f"{subdir.capitalize()} 模块",
            "desc": f"此目录包含与 `{subdir}` 相关的 Spark SQL 源码实现。",
            "files": []
        })

        # List files in the source directory up to 10
        actual_files = [f for f in os.listdir(os.path.join(full_path, subdir)) if os.path.isfile(os.path.join(full_path, subdir, f))]
        
        # Read a bit of context if it's unknown
        
        readme_path = os.path.join(target_dir, "README.md")
        with open(readme_path, "w", encoding="utf-8") as f:
            f.write(f"# {info['title']}\n\n")
            f.write(f"## 模块描述\n")
            f.write(f"{info['desc']}\n\n")
            
            f.write(f"## 关键类与文件\n")
            f.write("此目录下包含以下重要源码文件与子模块（部分核心内容）：\n\n")
            
            # Combine known files with actual files for completeness
            # Only list existing files explicitly if we defined them, plus a few dynamically found files
            files_to_list = list(dict.fromkeys(info['files'] + actual_files[:10]))
            
            for file in files_to_list:
                f.write(f"- `{file}`\n")
            
            f.write("\n")
            f.write(f"---\n*这是对 `{os.path.join(relative_path, subdir)}` 的源码功能结构总结。*\n")

for d in directories_to_scan:
    process_directory(d)

print("Markdown generated successfully.")
