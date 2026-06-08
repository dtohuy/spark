# Unsafe 模块

`unsafe` 模块是 Apache Spark 的核心底层支持模块，提供了对“Unsafe”级别操作的支持，包括直接内存操作、高速字符串处理和位操作，显著提升了 Spark 内部数据处理的性能。

## 主要功能
- **高性能内存管理**: 通过 `sun.misc.Unsafe` 和 `java.nio.DirectByteBuffer` 直接操作堆外内存（Off-heap Memory），避免 JVM 堆的垃圾回收压力，实现对 GB 级数据的快速序列化和反序列化。
- **高效的字符串处理**: `UTF8String` 提供了对字节数组形式 UTF-8 字符串的低层次操作，速度远超标准的 Java String。
- **校验与位操作**: 提供了字节数组的内存级比较、填充等操作（`ByteArrayMethods`）和位图操作（`BitSetMethods`）。
- **哈希计算**: 实现了针对内部结构（如 UnsafeRow）的快速哈希算法（`Murmur3_x86_32`）。

## 关键类和子包
- `Platform`: 封装了对 `sun.misc.Unsafe` 的核心调用，是整个模块的基础。
- `memory/`: 内存管理子系统。
    - `MemoryBlock`: 内存块的抽象。
    - `MemoryAllocator`: 内存分配器接口，包含 `HeapMemoryAllocator`（堆内）和 `UnsafeMemoryAllocator`（堆外）。
- `types/`: 核心数据类型。
    - `UTF8String`: Spark 内部表示 UTF-8 字符串的类。
    - `ByteArray`: 字节数组工具类。
    - `CalendarInterval`: 时间间隔类型。
- `hash/`: 哈希算法实现。
- `array/`: 基础数组操作优化。
- `bitset/`: 位图方法库。

## 目录结构
该模块主要位于 `org.apache.spark.unsafe` 及其子包下。