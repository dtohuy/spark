# 作业 UI (Jobs UI)

此目录包含了 Spark Web UI 中用于展示 "Jobs"（作业）和 "Stages"（阶段）详细信息的页面实现。这是用户调试作业性能和进度最常用的视图。

## 关键类 (Key Classes)

*   **`JobsTab` / `StagesTab`**: UI 中的主要标签页控制器。
*   **`AllJobsPage` / `JobPage`**: 渲染作业列表以及单个作业详情（包括它包含的 Stages）的 HTML 页面。
*   **`AllStagesPage` / `StagePage`**: 渲染 Stage 列表以及单个 Stage 详情（包括内部的 Task 列表、任务时间线、Shuffle 读取/写入统计等）的 HTML 页面。
*   **`PoolPage`**: 用于显示作业调度池（Fair Scheduler Pools）状态的页面。
