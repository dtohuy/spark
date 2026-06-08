# Resource Managers (资源管理器) 详解

本节将深入分析 `resource-managers/` 目录下的集群资源管理与调度模块。资源管理器负责在 Spark 集群中申请、分配和回收计算资源（CPU、内存等）。

## 1. `kubernetes` (Kubernetes 调度)

**功能概述**：Spark on Kubernetes 集成。允许 Spark 应用作为原生 Kubernetes Pod 运行，直接利用 Kubernetes 的资源管理、服务发现和命名空间隔离能力。这是云原生时代 Spark 部署的主流方向。

**关键子模块**：
- **`resource-managers/kubernetes/core/`**：
  - `KubernetesClient`：与 Kubernetes API Server 交互的客户端逻辑，用于创建和监控 Pod。
  - `KubernetesClusterManager`：实现 Spark 的 `ClusterManager` 接口，将 Kubernetes 资源映射为 Spark Executor。
- **`resource-managers/kubernetes/docker/`**：
  - 负责构建和推送 Spark 的 Docker 镜像，包含 Python 环境和 Java 依赖。
  - `DockerUtils`：管理镜像构建过程中的参数传递。
- **`resource-managers/kubernetes/examples/`**：
  - 大量使用示例，展示如何在 Kubernetes 环境中提交 Spark 作业（如 `spark-submit` 的 YAML 配置）。

## 2. `yarn` (Yet Another Resource Negotiator 调度)

**功能概述**：传统 Hadoop YARN 集群管理器。这是历史最悠久、生态最完善的 Spark 部署模式，支持 Application Master 管理和资源队列调度。

**关键子模块**：
- **`resource-managers/yarn/src/main/scala/org/apache/spark/deploy/yarn/`**：
  - `ApplicationMaster`：YARN 应用的主进程，负责向 ResourceManager 申请资源并启动 Executor 进程。
  - `YarnClusterManager`：将 Spark 逻辑映射到 YARN 的 Application Master 架构。
  - `YarnSparkHadoopUtil`：处理 YARN 环境下的安全认证 (UserGroupInformation) 与文件上传。
- **部署脚本**：
  - `yarn/src/main/scala/org/apache/spark/deploy/yarn/YarnClusterApplication.scala`：将 Spark 作业以 `Client` 的形式提交给 YARN。

## 3. Resource Managers 的架构差异

| 特性 | Kubernetes | Yarn |
| --- | --- | --- |
| **隔离单元** | Pod (容器级) | Container (进程/内存组) |
| **调度粒度** | 精细（基于标签/亲和性） | 粗粒度（基于队列） |
| **生态** | Cloud Native | Hadoop Legacy |
| **动态资源** | 支持 Dynamic Allocation (Spark 3.x+) | 支持 Dynamic Allocation |

## 4. 总结

`resource-managers/` 实现了 Spark 的平台无关性。无论是在云原生的 Kubernetes 环境还是传统的大数据 YARN 集群，Spark Core 都能通过统一的调度接口获得所需的计算资源并执行任务。这种抽象层设计是 Spark 能够广泛流行的关键因素之一。