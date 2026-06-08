# PySpark `DataFrame.show()` 执行路径全链路解析

## 概述

本文档完整追踪一次 `DataFrame.show()` 调用从 Python API 层出发，跨越 Py4J 边界进入 JVM，历经 Catalyst 逻辑优化、物理规划、准备阶段，最终通过 DAGScheduler 与 TaskScheduler 将任务分发至 Executor 并将结果打印至控制台的完整执行路径。

---

## 整体流程图

```
Python 层
  └─ DataFrame.show()                          [pyspark/sql/classic/dataframe.py]
        └─ _show_string() → self._jdf.showString(n, truncate, vertical)
              │
              │  ← Py4J 边界（Python → JVM）
              ▼
JVM 层（org.apache.spark.sql.classic）
  └─ Dataset.showString()                      [Dataset.scala]
        └─ getRows() → select(...).take(n+1)
              └─ withAction("head", ...) → collectFromPlan()
                    └─ SQLExecution.withNewExecutionId()
                          └─ qe.executedPlan                 ← 触发惰性计算链
                                │
                                ├─ QueryExecution.analyzed    （Analyzer 分析阶段）
                                ├─ QueryExecution.withCachedData
                                ├─ QueryExecution.optimizedPlan（Optimizer 优化阶段）
                                ├─ QueryExecution.sparkPlan   （物理规划阶段）
                                └─ QueryExecution.executedPlan（preparations 准备阶段）
                                      │
                                      ▼
                          SparkPlan.executeTake(n)
                                └─ getByteArrayRdd().collect()
                                      └─ SparkContext.runJob()
                                            └─ DAGScheduler.runJob()
                                                  └─ DAGScheduler.submitJob()
                                                        └─ eventProcessLoop.post(JobSubmitted)
                                                              └─ handleJobSubmitted()
                                                                    └─ submitMissingTasks()
                                                                          └─ TaskSchedulerImpl.submitTasks()
                                                                                └─ Executor.TaskRunner.run()
                                                                                      └─ ResultTask.runTask()
                                                                                            └─ rdd.iterator(partition)
```

---

## 第一阶段：Python API 层

### 1.1 入口：`DataFrame.show()`

**文件**：`python/pyspark/sql/dataframe.py`（公共接口，带 `@dispatch_df_method` 装饰器）

```python
# python/pyspark/sql/dataframe.py:886
@dispatch_df_method
def show(self, n: int = 20, truncate: Union[bool, int] = True, vertical: bool = False) -> None:
```

`@dispatch_df_method` 装饰器会将调用路由到具体实现类。

### 1.2 经典模式实现：`classic/DataFrame.show()`

**文件**：`python/pyspark/sql/classic/dataframe.py:284`

```python
def show(self, n: int = 20, truncate: Union[bool, int] = True, vertical: bool = False) -> None:
    print(self._show_string(n, truncate, vertical))
```

`show()` 直接调用 `_show_string()`，再将结果 `print` 到标准输出。

### 1.3 `_show_string()` —— Py4J 调用发起点

**文件**：`python/pyspark/sql/classic/dataframe.py:287`

```python
def _show_string(self, n=20, truncate=True, vertical=False) -> str:
    if isinstance(truncate, bool) and truncate:
        return self._jdf.showString(n, 20, vertical)   # ← 跨越 Py4J 边界
    else:
        return self._jdf.showString(n, int_truncate, vertical)
```

**关键点**：`self._jdf` 是一个 `py4j.java_gateway.JavaObject`，代表 JVM 端的 `org.apache.spark.sql.classic.Dataset` 对象。对 `self._jdf.showString(...)` 的调用通过 Py4J 协议序列化参数，经由本地 socket 发送到 JVM Gateway Server，并阻塞等待返回值（字符串）。

---

## 第二阶段：Py4J 边界跨越

### 2.1 Py4J 通信机制

**文件**：`python/pyspark/java_gateway.py:39`

PySpark 启动时，通过 `launch_gateway()` 函数以 `spark-submit` 命令启动一个 JVM 进程，并通过 socket 连接建立通信通道。

当 `PYSPARK_PIN_THREAD=true`（默认值）时，使用 `py4j.clientserver.ClientServer` 模式，Python 线程与 JVM 线程一一绑定，保证线程本地存储（ThreadLocal）的正确传递：

```python
# java_gateway.py:141
gateway = ClientServer(
    java_parameters=JavaParameters(port=gateway_port, auth_token=gateway_secret, auto_convert=True),
    python_parameters=PythonParameters(port=0, eager_load=False),
)
```

| 组件 | 说明 |
|------|------|
| `ClientServer` | 线程绑定模式，Python 线程与 JVM 线程一对一映射 |
| `JavaGateway` | 非绑定模式，多个 Python 线程共用一个 JVM 线程池 |
| `JavaObject` | Python 侧对 JVM 对象的代理，方法调用通过序列化 + socket 传递 |
| `GatewayServer` | JVM 侧的服务端，监听 socket，反序列化调用，执行并返回结果 |

### 2.2 跨边界的数据类型转换

- Python `int` → JVM `int`（通过 Py4J auto_convert）
- Python `bool` → JVM `boolean`
- JVM `String` → Python `str`（返回值直接传回，不涉及序列化 Row 数据）

**注意**：`showString` 在 JVM 侧完成所有计算，仅将最终格式化好的**字符串**回传到 Python，不传输任何 `Row` 对象，这是与 `collect()` 等操作的重要区别。

---

## 第三阶段：JVM 层 —— Dataset.showString()

### 3.1 `Dataset.showString()`

**文件**：`sql/core/src/main/scala/org/apache/spark/sql/classic/Dataset.scala:368`

```scala
private[sql] def showString(_numRows: Int, truncate: Int = 20, vertical: Boolean = false): String = {
    val numRows = _numRows.max(0).min(ByteArrayMethods.MAX_ROUNDED_ARRAY_LENGTH - 1)
    val tmpRows = getRows(numRows, truncate)    // ← 触发计算
    ...
    // 将行数据格式化为表格字符串
}
```

### 3.2 `Dataset.getRows()`

**文件**：`sql/core/src/main/scala/org/apache/spark/sql/classic/Dataset.scala:331`

```scala
private[sql] def getRows(numRows: Int, truncate: Int): Seq[Seq[String]] = {
    val newDf = commandResultOptimized.toDF()
    val castCols = newDf.logicalPlan.output.map { col =>
        Column(ToPrettyString(col))    // 将列值转换为可打印字符串
    }
    val data = newDf.select(castCols: _*).take(numRows + 1)    // ← 真正触发 Action
    ...
}
```

`take(n+1)` 调用 `withAction("head", limit(n+1).queryExecution)(collectFromPlan)`，进而进入执行链。

### 3.3 `Dataset.withAction()`

**文件**：`sql/core/src/main/scala/org/apache/spark/sql/classic/Dataset.scala:2261`

```scala
private def withAction[U](name: String, qe: QueryExecution)(action: SparkPlan => U) = {
    SQLExecution.withNewExecutionId(qe, Some(name)) {
        QueryExecution.withInternalError(s"""The "$name" action failed.""") {
            qe.executedPlan.resetMetrics()
            action(qe.executedPlan)    // ← 访问 executedPlan 触发全链路惰性计算
        }
    }
}
```

**关键设计**：`withAction` 通过 `SQLExecution.withNewExecutionId` 为本次执行生成唯一 ID，用于 Spark UI 展示和监听器通知。

---

## 第四阶段：QueryExecution 惰性计算链

**文件**：`sql/core/src/main/scala/org/apache/spark/sql/execution/QueryExecution.scala`

`QueryExecution` 将查询处理划分为多个惰性（lazy）阶段，每个阶段在被首次访问时才触发计算。访问 `executedPlan` 会顺序触发以下所有阶段：

```
analyzed → commandExecuted → tableVersionsRefreshed → normalized
    → withCachedData → optimizedPlan → sparkPlan → executedPlan
```

### 4.1 分析阶段（Analysis Phase）

**触发**：`qe.analyzed`

**核心类**：`org.apache.spark.sql.catalyst.analysis.Analyzer`

**文件**：`sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/analysis/Analyzer.scala:289`

```scala
class Analyzer(catalogManager: CatalogManager)
    extends RuleExecutor[LogicalPlan] ...

def executeAndCheck(plan: LogicalPlan, tracker: QueryPlanningTracker): LogicalPlan = {
    // 通过 HybridAnalyzer 执行分析规则
    HybridAnalyzer.fromLegacyAnalyzer(legacyAnalyzer = this).apply(plan, tracker)
}
```

**分析器职责**：
- 解析未解析的属性（`UnresolvedAttribute`）→ 绑定到 Catalog 中的具体列
- 解析未解析的函数（`UnresolvedFunction`）→ 绑定到注册的函数
- 类型推断与强制转换（`TypeCoercion`）
- 子查询分析

**执行机制**：`RuleExecutor.execute()`，以批次（Batch）方式迭代应用规则，直到达到不动点（Fixed Point）或最大迭代次数。

### 4.2 缓存替换

**触发**：`qe.withCachedData`

```scala
sparkSession.sharedState.cacheManager.useCachedData(normalized.clone())
```

若计划中的子树已被 `cache()` 缓存，则替换为 `InMemoryRelation`。

### 4.3 优化阶段（Optimization Phase）

**触发**：`qe.optimizedPlan`

**核心类**：`org.apache.spark.sql.catalyst.optimizer.Optimizer`

**文件**：`sql/catalyst/src/main/scala/org/apache/spark/sql/catalyst/optimizer/Optimizer.scala:51`

```scala
abstract class Optimizer(catalogManager: CatalogManager)
    extends RuleExecutor[LogicalPlan] with SQLConfHelper {

    def defaultBatches: Seq[Batch] = {
        val operatorOptimizationRuleSet = Seq(
            // 谓词下推
            PushDownPredicates,
            // 列裁剪
            ColumnPruning,
            // 常量折叠
            ConstantFolding,
            // Join 重排序
            ReorderJoin,
            // Limit 下推
            LimitPushDown,
            // 消除多余算子
            EliminateLimits,
            CollapseProject,
            // ... 共 100+ 条规则
        )
    }
}
```

**主要优化规则分类**：

| 类别 | 代表规则 | 说明 |
|------|----------|------|
| 谓词下推 | `PushDownPredicates` | 将 Filter 尽可能下推到数据源 |
| 列裁剪 | `ColumnPruning` | 消除不需要的列 |
| 常量折叠 | `ConstantFolding` | 在编译期计算常量表达式 |
| Join 优化 | `ReorderJoin` | 根据统计信息重排 Join 顺序 |
| 子查询重写 | `RewriteSubquery` | 将相关子查询转换为 Join |
| Limit 下推 | `LimitPushDown` | 将 LIMIT 下推减少数据传输 |

### 4.4 物理规划阶段（Physical Planning Phase）

**触发**：`qe.sparkPlan`

**核心流程**：`QueryExecution.createSparkPlan(planner, optimizedPlan.clone())`

```scala
def createSparkPlan(planner: SparkPlanner, plan: LogicalPlan): SparkPlan = {
    planner.plan(ReturnAnswer(plan)).next()    // 取第一个合法物理计划
}
```

**文件**：`sql/core/src/main/scala/org/apache/spark/sql/execution/SparkPlanner.scala:31`

```scala
class SparkPlanner(val session: SparkSession, val experimentalMethods: ExperimentalMethods)
    extends SparkStrategies {

    override def strategies: Seq[Strategy] =
        experimentalMethods.extraStrategies ++
        extraPlanningStrategies ++ (
        LogicalQueryStageStrategy ::
        PythonEvals ::
        new DataSourceV2Strategy(session) ::
        FileSourceStrategy ::
        DataSourceStrategy ::
        SpecialLimits ::          // ← 将 Limit 转换为 CollectLimitExec / LocalLimitExec
        Aggregation ::            // ← 将 Aggregate 转换为 HashAggregateExec 等
        Window ::
        JoinSelection ::          // ← 根据数据大小选择 BroadcastHashJoin 或 SortMergeJoin
        InMemoryScans ::
        BasicOperators :: Nil)    // ← 处理 Project、Filter、Sort 等基础算子
}
```

**规划器工作方式**（`QueryPlanner.plan()`）：
1. 遍历所有 `Strategy`，将逻辑算子 → 物理算子候选列表
2. 遇到 `PlanLater` 占位符则递归规划子树
3. 取第一个能够完整覆盖整棵树的物理计划

### 4.5 执行准备阶段（Preparation Phase）

**触发**：`qe.executedPlan`

**核心流程**：`QueryExecution.prepareForExecution(preparations, sparkPlan.clone())`

```scala
private val lazyExecutedPlan = LazyTry {
    assertOptimized()
    val plan = executePhase(QueryPlanningTracker.PLANNING) {
        QueryExecution.prepareForExecution(preparations, sparkPlan.clone())
    }
    tracker.setReadyForExecution()
    plan
}
```

**preparations 规则链**（`QueryExecution.preparations()`，`QueryExecution.scala:595`）：

```scala
Seq(
    InsertAdaptiveSparkPlan(...),      // 插入 AQE 自适应执行节点
    CoalesceBucketsInJoin,             // 合并 Bucket 数量
    PlanDynamicPruningFilters,         // 动态分区裁剪
    PlanSubqueries,                    // 规划子查询
    RemoveRedundantProjects,
    EnsureRequirements(),              // 确保分区和排序满足要求，插入 Exchange（Shuffle）
    InsertSortForLimitAndOffset,
    ReplaceHashWithSortAgg,
    RemoveRedundantSorts,
    DisableUnnecessaryBucketedScan,
    ApplyColumnarRulesAndInsertTransitions(...),
    CollapseCodegenStages()            // 将可代码生成节点合并为 WholeStageCodegenExec
)
```

**重要准备规则说明**：

| 规则 | 作用 |
|------|------|
| `InsertAdaptiveSparkPlan` | 将整个计划包裹在 `AdaptiveSparkPlanExec` 中以支持 AQE |
| `EnsureRequirements` | 检查父子节点的分区/排序要求，必要时插入 `ShuffleExchangeExec` |
| `CollapseCodegenStages` | 将连续的可代码生成算子（实现了 `CodegenSupport`）合并为 `WholeStageCodegenExec` |

#### 4.5.1 自适应查询执行（AQE）

当启用 AQE（`spark.sql.adaptive.enabled=true`，Spark 3.0+ 默认开启）时，`InsertAdaptiveSparkPlan` 将物理计划包裹在 `AdaptiveSparkPlanExec` 中：

**文件**：`sql/core/src/main/scala/org/apache/spark/sql/execution/adaptive/AdaptiveSparkPlanExec.scala:268`

```scala
def withFinalPlanUpdate[T](fun: SparkPlan => T): T = lock.synchronized {
    // 循环执行各个 QueryStage，收集 shuffle 统计信息
    // 根据实际数据量重新优化后续计划（如调整 Join 策略、合并小分区）
    while (!result.allChildStagesMaterialized) {
        // 提交 shuffle 阶段，等待完成，获取 MapOutputStatistics
        // 用真实统计数据重新规划
    }
    fun(finalPlan)    // 用最终计划执行 action
}
```

#### 4.5.2 全阶段代码生成（WholeStageCodegen）

**文件**：`sql/core/src/main/scala/org/apache/spark/sql/execution/WholeStageCodegenExec.scala:635`

`CollapseCodegenStages` 规则将实现了 `CodegenSupport` 接口的连续物理算子（如 `ProjectExec`、`FilterExec`、`HashAggregateExec` 等）合并为一个 `WholeStageCodegenExec` 节点。在执行时，该节点调用 `CodeGenerator` 动态生成 Java 字节码，将多个算子的 `produce()`/`consume()` 方法融合为单一的紧凑循环，消除虚函数调用和中间对象创建开销。

---

## 第五阶段：物理执行 —— SparkPlan.executeTake()

**文件**：`sql/core/src/main/scala/org/apache/spark/sql/execution/SparkPlan.scala`

由于 `show()` 内部调用的是 `take(n+1)`，最终触发的是 `executeTake(n)`：

### 5.1 `executeTake()` 分批扫描策略

```scala
def executeTake(n: Int): Array[InternalRow] = executeTake(n, takeFromEnd = false)

private def executeTake(n: Int, takeFromEnd: Boolean): Array[InternalRow] = {
    val limitScaleUpFactor = Math.max(conf.limitScaleUpFactor, 2)
    val childRDD = getByteArrayRdd(n, takeFromEnd)
    // 从第一个 partition 开始扫描，按需扩大扫描范围，避免扫描全部数据
    ...
    val res = sc.runJob(childRDD, ...)    // ← 提交 Spark Job
}
```

### 5.2 `getByteArrayRdd()` —— RDD 数据序列化

```scala
private def getByteArrayRdd(n: Int = -1, takeFromEnd: Boolean = false): RDD[(Long, ChunkedByteBuffer)] = {
    execute().mapPartitionsInternal { iter =>
        // 将 UnsafeRow 序列化为压缩字节流，减少网络传输量
        // 返回 (行数, 压缩字节) 的 RDD
    }
}
```

`execute()` 是最终触发 `doExecute()` 的方法：

```scala
final def execute(): RDD[InternalRow] = executeQuery {
    executeRDD.get    // 调用 doExecute()，由具体 SparkPlan 子类实现
}
```

---

## 第六阶段：SparkContext → DAGScheduler

### 6.1 `SparkContext.runJob()`

**文件**：`core/src/main/scala/org/apache/spark/SparkContext.scala:2496`

```scala
dagScheduler.runJob(rdd, cleanedFunc, partitions, callSite, resultHandler, localProperties.get)
```

### 6.2 `DAGScheduler.runJob()`

**文件**：`core/src/main/scala/org/apache/spark/scheduler/DAGScheduler.scala:997`

```scala
def runJob[T, U](...): Unit = {
    val waiter = submitJob(rdd, func, partitions, callSite, resultHandler, properties)
    ThreadUtils.awaitReady(waiter.completionFuture, Duration.Inf)    // 阻塞等待完成
    ...
}
```

### 6.3 `DAGScheduler.submitJob()` —— 事件驱动提交

**文件**：`core/src/main/scala/org/apache/spark/scheduler/DAGScheduler.scala:938`

```scala
def submitJob[T, U](...): JobWaiter[U] = {
    val jobId = nextJobId.getAndIncrement()
    val waiter = new JobWaiter[U](this, jobId, partitions.size, resultHandler)
    eventProcessLoop.post(JobSubmitted(       // ← 发布事件到 DAGScheduler 事件循环
        jobId, rdd, func2, partitions.toArray, callSite, waiter, ...))
    waiter
}
```

### 6.4 `DAGScheduler.handleJobSubmitted()` —— Stage 划分

**文件**：`core/src/main/scala/org/apache/spark/scheduler/DAGScheduler.scala:1328`

```scala
private[scheduler] def handleJobSubmitted(...): Unit = {
    // 从最终 RDD 向上递归，以 ShuffleDependency 为边界划分 Stage
    finalStage = createResultStage(finalRDD, func, partitions, jobId, callSite)
    // 提交 Stage
    submitStage(finalStage)
}
```

**Stage 划分规则**：
- 遇到 **宽依赖**（`ShuffleDependency`，如 `groupBy`、`join`）时划分新 Stage
- 遇到 **窄依赖**（`NarrowDependency`，如 `map`、`filter`）时合并到同一 Stage
- 最终结果 Stage 为 `ResultStage`；中间 Shuffle Stage 为 `ShuffleMapStage`

### 6.5 `DAGScheduler.submitMissingTasks()` —— Task 生成与提交

**文件**：`core/src/main/scala/org/apache/spark/scheduler/DAGScheduler.scala:1555`

```scala
private def submitMissingTasks(stage: Stage, jobId: Int): Unit = {
    // 为每个需要计算的 Partition 创建一个 Task
    val tasks: Seq[Task[_]] = stage match {
        case stage: ShuffleMapStage =>
            partitionsToCompute.map { id => new ShuffleMapTask(...) }
        case stage: ResultStage =>
            partitionsToCompute.map { id => new ResultTask(...) }    // ← show() 触发的是 ResultTask
    }
    taskScheduler.submitTasks(new TaskSet(tasks.toArray, ...))
}
```

---

## 第七阶段：TaskScheduler → Executor 执行

### 7.1 `TaskSchedulerImpl.submitTasks()`

**文件**：`core/src/main/scala/org/apache/spark/scheduler/TaskSchedulerImpl.scala:243`

```scala
override def submitTasks(taskSet: TaskSet): Unit = {
    // 创建 TaskSetManager（管理重试、本地性优先级等）
    // 调用 backend.reviveOffers() 触发资源分配
}
```

### 7.2 `SchedulerBackend` 分发任务

根据部署模式（Standalone / YARN / K8s），`CoarseGrainedSchedulerBackend` 将序列化后的 `TaskDescription` 通过 RPC 发送到对应 Executor。

### 7.3 `Executor.launchTask()`

**文件**：`core/src/main/scala/org/apache/spark/executor/Executor.scala:550`

创建并提交 `TaskRunner`（实现了 `Runnable`）到线程池执行。

### 7.4 `Executor.TaskRunner.run()` —— Task 执行核心

**文件**：`core/src/main/scala/org/apache/spark/executor/Executor.scala:785`

```scala
override def run(): Unit = {
    // 1. 反序列化 Task（包括 RDD 和执行函数）
    task = ser.deserialize[Task[Any]](taskDescription.serializedTask, ...)

    // 2. 执行 Task
    val res = task.run(
        taskAttemptId = taskId,
        attemptNumber = taskDescription.attemptNumber,
        metricsSystem = env.metricsSystem, ...)

    // 3. 序列化结果，回传给 Driver
    val serializedResult = ser.serialize(directResult)
    execBackend.statusUpdate(taskId, TaskState.FINISHED, serializedResult)
}
```

### 7.5 `ResultTask.runTask()` —— 最终执行

**文件**：`core/src/main/scala/org/apache/spark/scheduler/ResultTask.scala:78`

```scala
override def runTask(context: TaskContext): U = {
    val ser = SparkEnv.get.closureSerializer.newInstance()
    // 反序列化 RDD 和用户函数（从 broadcast 变量中取出）
    val (rdd, func) = ser.deserialize[(RDD[T], (TaskContext, Iterator[T]) => U)](
        ByteBuffer.wrap(taskBinary.value), ...)

    // 真正执行：遍历 RDD Partition，应用用户函数
    func(context, rdd.iterator(partition, context))
}
```

`rdd.iterator(partition, context)` 会沿着 RDD 依赖链向上递归，最终到达数据源（如 `FileScanRDD`、`ParallelCollectionRDD` 等）读取数据，并通过各算子的处理流水线（可能已被 WholeStageCodegen 融合为单一函数）将数据逐行推送回 Driver。

---

## 第八阶段：结果回流与打印

```
Executor ResultTask.runTask()
    → 数据序列化（UnsafeRow → ChunkedByteBuffer）
    → 通过 RPC 回传 Driver
    → DAGScheduler.handleTaskCompletion()
    → JobWaiter.taskSucceeded()
    → SparkPlan.executeCollect() / executeTake() 收集所有 Partition 结果
    → SparkPlan.decodeUnsafeRows() 解压缩、反序列化
    → Dataset.getRows() 将 InternalRow 格式化为字符串
    → Dataset.showString() 构建表格字符串
    → Python ← Py4J ← JVM（字符串通过 socket 回传）
    → DataFrame._show_string() 返回字符串
    → DataFrame.show() → print() 输出至控制台
```
