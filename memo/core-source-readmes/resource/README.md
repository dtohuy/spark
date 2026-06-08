# resource

**用途 (Purpose)**:
管理和调度额外的计算资源（如 GPU 或 FPGA）。支持 Spark 在 Kubernetes、YARN 或 Standalone 模式下的资源感知调度。

**主要文件/类 (Key Files/Classes)**:
- `ResourceAllocator.scala`: 跟踪在 Executor 或 Worker 上可用/已分配资源的组件。
- `ResourceInformation.scala`: 描述特定资源的信息。
- `ResourceDiscoveryScriptPlugin.scala`: 通过外部脚本发现节点上资源的插件。
