import os
import sys
n=int(input())
ans = 0
# 状态标记数组
col = [False] * 20   # 列
dg = [False] * 40    # 副对角线 r+c
udg = [False] * 40   # 主对角线 r-c+n

def DFS(u):
  global ans
  if u==n:
    ans+=1
    return
  
  for i in range(n):
    if not col[i] and not dg[u+i] and not udg[u-i+n]:
      col[i] = dg[u + i] = udg[u - i + n] = True
      DFS(u+1)
      col[i] = dg[u + i] = udg[u - i + n] = False

DFS(0)
print(ans)    