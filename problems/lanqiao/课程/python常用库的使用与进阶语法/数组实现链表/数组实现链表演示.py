#  用数组实现双向链表演示

import sys
N=int(input())
data=list(map(int,sys.stdin.readline().split()))
next_ptr=[i+1 for i in range(N-1)]+[-1]
pre_ptr=[-1]+[i-1 for i in range(1,N)]
is_deleted=[False]*(N)

# 1. 删除下标为 i 的元素
def delete(i):
    is_deleted[i]=True
    left, right = pre_ptr[i], next_ptr[i]
    if left != -1: next_ptr[left] = right # 让前一个指向后一个
    if right != -1: pre_ptr[right] = left # 让后一个指向前一个

# 2. 在下标为 i 的元素后面插入新值 val
def add(i, val):
    # i 是当前节点下标, val 是要插入的值
    new_idx = len(data) # 新元素的下标
    data.append(val)
    
    # 建立新节点的指向
    right=next_ptr[i]
    left=i
    next_ptr.append(right)
    pre_ptr.append(left)
    
    # 修改原链表节点的指向
    if right != -1:
        pre_ptr[right] = new_idx
    right = new_idx
