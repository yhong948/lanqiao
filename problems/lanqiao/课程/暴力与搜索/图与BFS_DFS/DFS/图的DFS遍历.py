import sys
# 设置递归深度，防止极端的深路径导致崩溃
sys.setrecursionlimit(25000)

def solve_recursive():
    data = sys.stdin.read().split()
    if not data: return
    n, e = int(data[0]), int(data[1])
    
    # 建立邻接表
    adj = [[] for _ in range(n)]
    for i in range(e):
        u, v = int(data[2 + i*2]), int(data[3 + i*2])
        adj[u].append(v)
    
    # 排序邻居，满足“优先访问编号最小”
    for i in range(n):
        adj[i].sort()

    visited = [False] * n
    res = []

    def dfs(u):
        visited[u] = True
        res.append(u) # 访问当前点
        for v in adj[u]:
            if not visited[v]:
                dfs(v) # 只要没访问过，就钻进去

    # 处理不连通图：从 0 到 n-1 依次检查
    for i in range(n):
        if not visited[i]:
            dfs(i)
    
    print(" ".join(map(str, res)) + " ")

def solve_stack():
    data = sys.stdin.read().split()
    if not data: return
    n, e = int(data[0]), int(data[1])
    
    adj = [[] for _ in range(n)]
    for i in range(e):
        u, v = int(data[2 + i*2]), int(data[3 + i*2])
        adj[u].append(v)
    
    # 注意：为了让栈弹出时是最小编号，我们要对邻居进行【降序排序】
    for i in range(n):
        adj[i].sort(reverse=True)

    visited = [False] * n
    res = []

    for i in range(n):
        if not visited[i]:
            # 手动模拟栈
            stack = [i]
            while stack:
                u = stack.pop()
                if not visited[u]:
                    visited[u] = True
                    res.append(u)
                    # 将邻居压入栈
                    # 因为我们用了 sort(reverse=True)，最小的编号会在栈顶
                    for v in adj[u]:
                        if not visited[v]:
                            stack.append(v)

    print(" ".join(map(str, res)) + " ")

solve_stack()
