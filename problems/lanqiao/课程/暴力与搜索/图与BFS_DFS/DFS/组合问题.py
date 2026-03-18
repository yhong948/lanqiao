import os
import sys
sys.setrecursionlimit(20000)
n,m=map(int,input().split())
path=[]

def DFS(u,start):
  if u==m:
    print(' '.join(map(str,path)))
    return

  for i in range(start,n+1):
    path.append(i)

    DFS(u+1,i+1)

    path.pop()

DFS(0,1)