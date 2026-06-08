# ui

**用途 (Purpose)**:
提供基于 Web 的用户界面 (Spark UI)，用于监控正在运行或历史应用程序的状态、执行计划、资源消耗、环境配置等。

**主要文件/类 (Key Files/Classes)**:
- `SparkUI.scala` (在顶层): UI 的主要入口。
- `jobs/`, `stages/`, `storage/`, `env/`: 表示 UI 中不同选项卡页面的实现包。
- `ConsoleProgressBar.scala`: 在控制台中显示命令行进度条。
