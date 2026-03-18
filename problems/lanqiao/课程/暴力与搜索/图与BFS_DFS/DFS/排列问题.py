import os
import sys
n=int(input())
path = []                # 存储当前的排列
used = [False] * (n + 1) # 标记数组，used[i]表示数字i是否被占用

def DFS(u):
  if u==n:
    print(' '.join(map(str,path)))
    return 
  
  for i in range(1,n+1):
    if not used[i]:
      path.append(i)
      used[i]=True
      #递归处理下一层
      DFS(u+1)

      #回溯过程
      used[i] = False   #恢复状态：标记为未使用
      path.pop()        #撤销决策：把数字 i 拿走

DFS(0)