'''
解法:暴力枚举
'''
import os
import sys
content=sys.stdin.read().splitlines()
beautiful_set=set()
result=''
new_content=sorted(content,key=len)
for word in new_content:
  if len(word)==1 or (''.join(sorted(word[:-1])) in beautiful_set):
    beautiful_set.add(''.join(sorted(word)))
    #因为题目要求可以调整顺序，所以要用''.join(sorted(word))来统一以从小到大的字符串排列来放进set中，方便后续比较
    if len(word)>len(result):
      result=word
    if len(word)==len(result) and word<result:
      result=word
print(result)