#大顶堆+反悔贪心
import os
import sys
import heapq

points=[]
n,m,o=map(int,input().split())
for i in range(n):
  a,b,c=map(int,input().split())
  points.append([c,a,b])

points.sort()   #默认按列表第一个值排序

ans=float('inf')    #设为正无穷大
cur_stock,cur_cost,heap=0,0,[]
for distance,price,stock in points:
  cur_stock+=stock
  cur_cost+=stock*price
  heapq.heappush(heap,[-price,stock])    #构建大顶堆

  while cur_stock>m:
    diff=cur_stock-m
    if heap[0][1]>diff:
      heap[0][1]-=diff
      cur_stock-=diff
      cur_cost-=diff*(-heap[0][0])
    else:
      p,s=heapq.heappop(heap)
      cur_stock-=s
      cur_cost-=(-p)*s     #注意大顶堆要加负号

  if cur_stock==m:
    ans=min(ans,distance*o+cur_cost)

if ans == float('inf'):
    print(-1)
else:
    print(int(ans))