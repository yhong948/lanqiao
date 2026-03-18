#一维前缀和:
n=int(input())
a=[0]+list(map(int,input().split()))
sum=[0]*(n+1)
for i in range(1,n+1):
    sum[i]=sum[i-1]+a[i]


#一维差分
a = [0]+list(map(int,input().split()))
n = len(a) - 1
    
# 1. 初始化差分数组 (比原数组多开一个空间防止 r+1 越界)
diff = [0] * (n + 2)
    
# 定义区间修改函数
def insert(l, r, c):
    diff[l] += c
    diff[r + 1] -= c

# 2. 构建差分数组：把原数组的值看作是 [i, i] 区间的增量
for i in range(1, n + 1):
    insert(i, i, a[i])
    
# 3. 执行区间修改：例如区间 [1, 3] 加 10
insert(1, 3, 10)
    
# 4. 还原数组：对差分数组求前缀和
# 为了直接在 diff 上操作，我们可以原地累加
for i in range(1, n + 1):
    a[i]=diff[i]+a[i-1]


#二维前缀和
n,m=map(int,input().split())
a=[[0]*(m+1) for _ in range(n+1)]
sum=[[0]*(m+1) for _ in range(n+1)]
for i in range(1,n+1):
    for j in range(1,n+1):
        sum[i][j]=a[i][j]+sum[i-1][j]+sum[i][j-1]-sum[i-1][j-1]

x1,y1,x2,y2=map(int,input().split())
print(sum[x2][y2]-sum[x1-1][y2]-sum[x2][y1-1]+sum[x1-1][y1-1])

#二维差分
n,m=map(int,input().split())
original = [[0]*(m+1) for _ in range(n+1)]
# 1. 初始化差分矩阵
diff = [[0] * (m + 2) for _ in range(n + 2)]
    
# 定义区域修改函数
def insert(x1, y1, x2, y2, c):
    diff[x1][y1] += c
    diff[x2 + 1][y1] -= c
    diff[x1][y2 + 1] -= c
    diff[x2 + 1][y2 + 1] += c

# 2. 构建差分矩阵
for i in range(1, n + 1):
    for j in range(1, m + 1):
        insert(i, j, i, j, original[i][j])
            
# 3. 执行区域修改：(1,1)到(2,2)全部加 5
insert(1, 1, 2, 2, 5)
    
# 4. 还原矩阵：求二维前缀和
# 结果存放在 res 矩阵中
res = [[0] * (m + 1) for _ in range(n + 1)]
for i in range(1, n + 1):
    for j in range(1, m + 1):
        # 二维前缀和公式
        res[i][j] = res[i-1][j] + res[i][j-1] - res[i-1][j-1] + diff[i][j]