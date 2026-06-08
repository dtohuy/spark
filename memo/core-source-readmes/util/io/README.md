# IO 缓冲区工具 (IO Buffer Utilities)

此目录包含针对 I/O 操作和字节缓冲区（ByteBuffer）处理的优化工具类，特别针对需要分块处理大块数据的场景。

## 关键类 (Key Classes)

*   **`ChunkedByteBuffer`**: 表示一个由多个独立的 `ByteBuffer` 组成的大缓冲区。这在读取大于 2GB（Java 数组大小限制）的数据块或避免分配巨大的连续内存区域时非常有用。
*   **`ChunkedByteBufferOutputStream`**: 一个 `OutputStream` 实现，它将数据写入到多个特定大小的内存块中，最终生成一个 `ChunkedByteBuffer`。
