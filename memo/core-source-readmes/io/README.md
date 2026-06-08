# io

**用途 (Purpose)**:
处理底层的输入/输出流和数据压缩机制，用于内存数据的溢出、网络传输或序列化。

**主要文件/类 (Key Files/Classes)**:
- `CompressionCodec.scala`: 压缩编解码器的接口（如 LZ4, LZF, Snappy, Zstd），用于压缩 RDD 分区、广播变量或 Shuffle 数据。
