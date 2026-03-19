#频繁删除用链表，且改动前后值，用双向链表
#频繁找最小值，用小顶堆
#由于要不断调整堆中的元素，使用懒惰删除校验
import sys
import heapq
N,K=map(int,sys.stdin.readline().split())
data=list(map(int,sys.stdin.readline().split()))
next_ptr=[i+1 for i in range(N-1)]+[-1]
pre_ptr=[-1]+[i-1 for i in range(1,N)]
heap=[]
for idx,e in enumerate(data):
  heapq.heappush(heap,(e,idx))

#记录哪些位置已经被删除了
is_deleted=[False]*(N)
cnt=0
while cnt<K:
  e,idx=heapq.heappop(heap)
  #懒惰删除校验
  if e!=data[idx]:
    continue
  is_deleted[idx]=True
  cnt+=1
  
  left=pre_ptr[idx]
  right=next_ptr[idx]
  #处理左邻居
  if left!=-1:
    data[left]+=data[idx]
    # 关键：直接把更新后的邻居压入堆，不用管堆里那个旧的
    heapq.heappush(heap,(data[left],left))
    next_ptr[left]=right
  #处理右邻居
  if right!=-1:
    data[right]+=data[idx]
    heapq.heappush(heap,(data[right],right))
    pre_ptr[right]=left

for i in range(N):
  if not is_deleted[i]:
    print(data[i],end=' ')