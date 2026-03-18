'''
解题思路:枚举+动态规划
'''
import os
import sys
n=int(input())
trees=[0]+list(map(int,sys.stdin.read().split()))
ans=1
#枚举所有可能的公差
for d in range(1,n):
  dp=[1]*(n+1)
  for i in range(d+1,n+1):   #重要！！！   从d+1开始枚举有效降低时间复杂度
    if trees[i]>trees[i-d]:
      dp[i]=dp[i-d]+1
    ans=max(ans,dp[i])

print(ans)
#解题思路：问题转化为：在给定高度序列中，寻找一个最长的等差数列（下标），使得对应的高度值严格递增
#使用动态规划：先枚举所有可能的公差,在设一个dp数组表示以第i个树为结尾在该公差下留下最多的树的数量