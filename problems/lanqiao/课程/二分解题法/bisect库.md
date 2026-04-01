# bisect 库

> 它的核心作用是：**在有序数组中用二分法查找插入位置**。

## 1. Python 中 `bisect` 库的介绍

`bisect` 是 Python 的一个标准库，用来在 **已经排好序的列表** 中进行二分查找。

它本身不会帮你排序整个数组，而是：

- 快速找到某个数应该插入到哪里
- 判断某个数应该落在有序区间的左边界还是右边界
- 配合列表插入，维护一个“始终有序”的序列

它的底层思想就是 **二分查找**，所以查找位置很快。

不过要注意：

- `bisect` 适用于 **有序列表**
- 如果原列表无序，二分结果没有意义
- `bisect` 负责找位置很快，但 Python 列表真正插入元素时仍然要移动元素

最常见导入方式：

```python
import bisect
```

也可以这样导入常用函数：

```python
from bisect import bisect_left, bisect_right, insort_left, insort_right
```

## 2. `bisect` 常用函数及时间复杂度

### 2.1 `bisect_left(a, x)`

作用：

- 在有序数组 `a` 中，找到 `x` 应该插入的 **最左位置**
- 如果数组里已经有多个 `x`，返回最左边那个 `x` 的位置

时间复杂度：

- 查找位置：`O(log n)`

示例：

```python
from bisect import bisect_left

a = [1, 2, 2, 2, 5]
pos = bisect_left(a, 2)
print(pos)  # 1
```

### 2.2 `bisect_right(a, x)` / `bisect(a, x)`

作用：

- 在有序数组 `a` 中，找到 `x` 应该插入的 **最右位置**
- 如果数组里已经有多个 `x`，返回最右边那个 `x` 的后一个位置
- `bisect(a, x)` 和 `bisect_right(a, x)` 等价

时间复杂度：

- 查找位置：`O(log n)`

示例：

```python
from bisect import bisect_right

a = [1, 2, 2, 2, 5]
pos = bisect_right(a, 2)
print(pos)  # 4
```

### 2.3 `insort_left(a, x)`

作用：

- 先用二分找到 `x` 的最左插入位置
- 再把 `x` 插入列表
- 插入后列表仍然保持有序

时间复杂度：

- 找位置：`O(log n)`
- 列表插入：`O(n)`
- 总体：`O(n)`

示例：

```python
from bisect import insort_left

a = [1, 2, 2, 5]
insort_left(a, 2)
print(a)  # [1, 2, 2, 2, 5]
```

### 2.4 `insort_right(a, x)` / `insort(a, x)`

作用：

- 先找到 `x` 的最右插入位置
- 再插入列表
- `insort(a, x)` 和 `insort_right(a, x)` 等价

时间复杂度：

- 找位置：`O(log n)`
- 列表插入：`O(n)`
- 总体：`O(n)`

示例：

```python
from bisect import insort_right

a = [1, 2, 2, 5]
insort_right(a, 2)
print(a)  # [1, 2, 2, 2, 5]
```

### 2.5 左右边界的意义

对于有序数组 `a`：

- `bisect_left(a, x)`：返回第一个 `>= x` 的位置
- `bisect_right(a, x)`：返回第一个 `> x` 的位置

所以常见结论有：

- 判断 `x` 是否存在：看 `left < n and a[left] == x`
- 统计 `x` 出现次数：`bisect_right(a, x) - bisect_left(a, x)`
- 求小于 `x` 的元素个数：`bisect_left(a, x)`
- 求小于等于 `x` 的元素个数：`bisect_right(a, x)`

通用模板：

```python
from bisect import bisect_left, bisect_right

a = [1, 2, 2, 2, 5, 7]
x = 2

left = bisect_left(a, x)
right = bisect_right(a, x)

count = right - left
print(left, right, count)  # 1 4 3
```

一句话记忆：

> `left` 找的是“第一个大于等于”，`right` 找的是“第一个大于”。

## 3. 使用 `bisect` 解题的场景

`bisect` 最适合的题目特征是：

- 数组本身有序，或者可以先排序
- 需要快速找某个值的左右边界
- 需要统计满足条件的元素个数
- 需要在有序序列中动态插入元素

常见场景如下。

### 3.1 查找某个数的出现区间

比如题目要求：

- 找某个数第一次出现的位置
- 找某个数最后一次出现的位置
- 统计某个数出现了多少次

这类题可以直接用：

- 左边界：`bisect_left`
- 右边界：`bisect_right`

### 3.2 统计区间内元素个数

比如在排好序的数组中求：

- 有多少个数 `< x`
- 有多少个数 `<= x`
- 有多少个数落在 `[l, r]` 中

常见写法：

```python
from bisect import bisect_left, bisect_right

a = [1, 2, 2, 4, 5, 7, 9]
l, r = 2, 5

ans = bisect_right(a, r) - bisect_left(a, l)
print(ans)  # 4
```

### 3.3 二分答案过程中做计数

很多题目是：

- 先猜一个答案 `mid`
- 再判断有多少元素满足 `<= mid` 或 `< mid`

这种“**二分答案 + 计数**”的题，经常要配合 `bisect` 来写判断函数。

例如：

- 第 `k` 小问题
- 距离不超过某值的数对个数
- 某个阈值下满足条件的元素数量

### 3.4 维护有序序列

如果题目中数据是一个个加入的，并且你希望这个序列始终有序，可以用：

- `insort_left`
- `insort_right`

不过要注意：

- 这种写法适合数据范围不太大时使用
- 因为 Python 列表插入的总复杂度是 `O(n)`
- 如果数据非常大、插入非常频繁，可能会超时

### 3.5 贪心、前缀、离线处理中的边界定位

有些题会先排序，再不断问：

- 某个值应该插到哪里
- 某一段合法区间的左右端点在哪里
- 前面有多少元素满足条件

这时 `bisect` 经常能把“枚举 + 查找”优化成“枚举 + 二分”。

## 4. 使用 `bisect` 时的注意点

- 一定要保证操作前列表已经有序
- `bisect` 查找快，但插入不一定快
- `bisect_left` 和 `bisect_right` 的区别一定要分清
- 如果题目只是查边界，通常非常适合 `bisect`
- 如果题目要求频繁插入、删除、查询第 k 小，`bisect + list` 不一定够快

一句话总结：

> `bisect` 的本质是“在有序数组中快速找边界”，特别适合处理边界、计数、区间统计和二分答案中的判定问题。
