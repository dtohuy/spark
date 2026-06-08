# security

**用途 (Purpose)**:
处理 Spark 应用程序的安全性，包括身份认证、权限映射、安全通信的加密支持和 Hadoop 凭据（Delegation Tokens）管理。

**主要文件/类 (Key Files/Classes)**:
- `CryptoStreamUtils.scala`: 提供 I/O 加密功能的实用工具。
- `HadoopDelegationTokenProvider.scala`: 获取和续期 Hadoop 服务的安全令牌（HDFS, HBase 等）。
- `ShellBasedGroupsMappingProvider.scala`: 将用户映射到其所属的用户组以进行权限控制。
