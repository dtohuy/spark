# serializer

**用途 (Purpose)**:
提供对象序列化和反序列化的框架，用于网络传输数据、将数据写入磁盘以进行 Shuffle 操作或缓存到内存/磁盘。

**主要文件/类 (Key Files/Classes)**:
- `Serializer.scala`: 序列化器的抽象基类。
- `JavaSerializer.scala`: 使用标准 Java 序列化。
- `KryoSerializer.scala`: 基于 Kryo 库的序列化实现，通常比 Java 序列化更快、更紧凑。
