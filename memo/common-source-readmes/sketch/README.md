# Sketch 模块

`sketch` 模块提供了一系列概率数据结构和算法，用于在超大规模数据处理中提供近似计算能力，以极小的空间和时间成本换取结果的近似精度。

## 主要功能
- **空间高效的概率数据结构**: 用于近似集合成员检测（membership check）和频率估计（frequency estimation）。
- **去重与基数估计**: 支持近似计算数据流中的唯一元素数量（Distinct Counting）。
- **灵活的序列化**: 支持从 InputStream 和 byte[] 进行二进制格式的读写，并包含版本控制机制。

## 关键类和算法
- `BloomFilter`: 布隆过滤器，是一种空间效率极高的概率型数据结构，用于判断一个元素是否可能存在于集合中。支持两种二进制格式版本（V1 和 V2），其中 V2 修复了 V1 中的整数截断问题。
- `CountMinSketch`: Count-Min Sketch，用于近似估计数据流中每个元素的出现频率（如 Top-K 查询、去重等场景）。基于多个哈希函数和二维计数数组实现。
- `BitArray`: 底层的位图实现，用于存储大量的 0/1 状态。
- `Murmur3_x86_32`: MurmurHash3 的 x86 32位实现，提供了快速的非加密哈希函数。
- `Platform`: 提供了 Unsafe 操作的封装，用于优化数组的内存访问和操作。

## 目录结构
该模块主要位于 `org.apache.spark.util.sketch` 包下。