# 数组实现链表与双向链表（Python 笔记）

## 1. 核心思路

数组模拟链表的本质是：**用下标充当“指针”**。

- `e[i]`：第 `i` 个节点存的值
- `ne[i]`：单链表中 `i` 的后继下标（next）
- `l[i]`、`r[i]`：双向链表中 `i` 的前驱/后继下标
- `idx`：下一个可用节点下标（相当于内存分配器）

这种写法在算法题里很常见，优点是常数小、可控、不会频繁创建对象。

## 2. 数组实现单链表

### 2.1 模板代码（头插 + 指定位置后插 + 删除）

```python
# 预分配
N = 100010
e = [0] * N
ne = [-1] * N
head = -1
idx = 0


def add_to_head(x: int) -> None:
    """头插: O(1)"""
    global head, idx
    e[idx] = x
    ne[idx] = head
    head = idx
    idx += 1


def add_after(k: int, x: int) -> None:
    """在下标 k 的节点后插入: O(1)"""
    global idx
    e[idx] = x
    ne[idx] = ne[k]
    ne[k] = idx
    idx += 1


def remove_head() -> None:
    """删除头结点: O(1)"""
    global head
    if head != -1:
        head = ne[head]


def remove_after(k: int) -> None:
    """删除 k 的后继节点: O(1)"""
    if ne[k] != -1:
        ne[k] = ne[ne[k]]


def to_list() -> list[int]:
    res = []
    i = head
    while i != -1:
        res.append(e[i])
        i = ne[i]
    return res
```

### 2.2 使用示例

```python
add_to_head(3)      # 3
add_to_head(2)      # 2 -> 3
add_to_head(1)      # 1 -> 2 -> 3
add_after(1, 99)    # 在值为2的节点(下标1)后插入，1 -> 2 -> 99 -> 3
remove_head()       # 2 -> 99 -> 3
```

## 3. 数组实现双向链表

常见写法是设置两个哨兵节点：

- `0`：左哨兵（head sentinel）
- `1`：右哨兵（tail sentinel）

初始时 `0 <-> 1`，真实数据节点从 `idx = 2` 开始分配。

### 3.1 模板代码（任意位置 O(1) 插删）

```python
N = 100010
e = [0] * N
l = [0] * N
r = [0] * N
idx = 2


def init() -> None:
    global idx
    r[0] = 1
    l[1] = 0
    idx = 2


def add_after(k: int, x: int) -> None:
    """在节点 k 后插入 x: O(1)"""
    global idx
    e[idx] = x
    l[idx] = k
    r[idx] = r[k]
    l[r[k]] = idx
    r[k] = idx
    idx += 1


def add_before(k: int, x: int) -> None:
    """在节点 k 前插入 x: O(1)"""
    add_after(l[k], x)


def remove(k: int) -> None:
    """删除节点 k: O(1)"""
    r[l[k]] = r[k]
    l[r[k]] = l[k]


def to_list() -> list[int]:
    res = []
    i = r[0]
    while i != 1:
        res.append(e[i])
        i = r[i]
    return res
```

### 3.2 使用示例

```python
init()
add_after(0, 10)       # 10
add_after(0, 20)       # 20, 10
add_before(1, 30)      # 20, 10, 30（在右哨兵前插，相当于尾插）
remove(2)              # 删除下标2节点（第一个插入的10）
```

## 4. 与“类 + 对象”实现的比较

### 4.1 类对象写法（示意）

```python
class Node:
    def __init__(self, val=0):
        self.val = val
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = Node()  # 左哨兵
        self.tail = Node()  # 右哨兵
        self.head.next = self.tail
        self.tail.prev = self.head

    def add_after(self, node: Node, val: int) -> Node:
        x = Node(val)
        x.prev = node
        x.next = node.next
        node.next.prev = x
        node.next = x
        return x

    def remove(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev
```

### 4.2 对比总结

| 维度 | 数组模拟链表 | 类 + 对象链表 |
| --- | --- | --- |
| 指针表示 | 下标（`int`） | 对象引用（`Node`） |
| 内存分配 | 预分配，连续数组 | 动态分配，离散对象 |
| 常数性能 | 通常更快 | 通常更慢 |
| 可读性 | 偏“竞赛风格” | 更贴近工程直觉 |
| 调试难度 | 需要关注下标合法性 | 需要关注引用关系 |
| 适用场景 | OJ/竞赛、高性能模板 | 日常开发、教学、业务代码 |

## 5. 结论

- 你在刷题时，优先掌握数组模拟链表模板，稳定且高效。
- 在工程代码里，优先使用类和对象，语义更清晰、可维护性更好。
- 双向链表用哨兵节点能大幅减少边界判断，建议固定成模板记忆。
