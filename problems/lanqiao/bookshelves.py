"""
解题思路:置换环+动态规划
"""
import os
import sys
count=0
n=int(input())
books=list(map(int,sys.stdin.read().split()))
circles=[False]*(n+1)    #标记是否已经成环了
count=0    #记录环的个数
for i in range(1,n+1):
  if not circles[i]:
    location=i
    while not circles[location]:
      circles[location]=True
      location=books[location-1]
    count+=1
print(n-count)


# 解题思路:找置换环
'''
位置1的书是3 → 应该去位置3
位置2的书是1 → 应该去位置1
位置3的书是2 → 应该去位置2
追踪环:
从位置1开始:
位置1 → 位置3(因为书3应该去位置3)
位置3 → 位置2(位置3的书是2,应该去位置2)
位置2 → 位置1(位置2的书是1,应该去位置1)
我们回到了起点,得到一个环:1 → 3 → 2 → 1

我们可以发现环的长度-1就是置换次数

对于该题，我们只需找到所有的置换环即可，而总置换次数就是所有环的长度加起来-1*环的个数，即n-环的个数
我们只需用动态规划记录每个位置是否已经成环即可
'''