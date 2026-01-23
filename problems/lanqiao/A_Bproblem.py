'''
解题思路:动态规划+前缀和
'''
import os
import sys
import math
L=int(input())
dp=[0]*(L+1)   #dp[]用于储存从1到L每个数的约数个数
for i in range(1,L+1):
  count=0
  for j in range(i,L+1,i):
    dp[j]+=1    #重要！！！！  使用该方式有效降低了时间复杂度  

s=[0]*(L+1)     #s[]用于储存前缀和
for i in range(1,L+1):
  s[i]=s[i-1]+dp[i]    #重要！！！ 前缀和的基本表示方式

result=0
for i in range(1,L):
  result+=dp[i]*s[L-i]

print(result)
#解题思路：1.Xa*Xb=p,Ya*Yb=q,使p+q<=L即可
#         2.用dp[]来计算p和q的约数个数(也就是对应的向量数)，用s[]来记录前缀和(即p能取到对应数前所有可能的向量数,避免重复计算增加时间复杂度)