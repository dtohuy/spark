# input

**用途 (Purpose)**:
提供读取特殊输入格式的数据流的辅助类，主要用于与 Hadoop InputFormat 集成，处理二进制或自定义文本格式。

**主要文件/类 (Key Files/Classes)**:
- `WholeTextFileInputFormat.scala` & `WholeTextFileRecordReader.scala`: 用于将整个文件作为一条记录读取（`SparkContext.wholeTextFiles` 的底层实现）。
- `PortableDataStream.scala`: 用于在不将整个文件加载到内存的情况下读取文件数据的抽象。
