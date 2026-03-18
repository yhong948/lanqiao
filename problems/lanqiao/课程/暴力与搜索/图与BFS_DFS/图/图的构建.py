#邻接表：这是处理显式图（有点有边）最常用的方法。它用一个列表或字典，记录每个点“指向了谁”。
#据结构：List[List] 或 dict
#用场景：边数较少（稀疏图）
n=int(input())
edges=list(map(int,input().split()))
# 假设输入边是: (0, 1), (0, 2), (1, 2)
adj=[[] for i in range(n)]
for u,v in edges:
    adj[u].append(v)
# 结果: [[1, 2], [2], []]
# 表示 0 指向 1,2；1 指向 2；2 谁也不指



#邻接矩阵：用一个二维数组来表示点与点之间是否有边。
#数据结构：n x n 的二维列表
#适用场景：点数较少（比如 N<1000），且点之间连线非常密集（稠密图）
matrix=[[0]*(n) for i in range(n)]
for u, v in edges:
    matrix[u][v] = 1 # 1表示有边，0表示没边
# 检查 0 和 1 是否相连： if matrix[0][1] == 1:


#隐式图—— 迷宫类
#这种图不需要额外构建。你只需要在 DFS 时，通过逻辑计算出邻居。
#适用场景：迷宫、棋盘、地图。
# 迷宫中坐标 (r, c) 的邻居
rows,cols=map(int,input().split())
maze=[]
for i in range(rows):
    arr=list(map(int,input().split()))
    maze.append(arr)
directions = [(0, 1), (0, -1), (1, 0), (-1, 0)] # 上下左右
def dfs(r, c):
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] == 0:
            # 这里逻辑上就是在访问 (r,c) 指向的邻居节点 (nr, nc)
            dfs(nr, nc)


#如何选择构建方式？
#1.题目给了具体的点和边（u, v）：如果 N很大（上万），边很少 →邻接表（省空间）。
#2.如果N很小（几百），边很多 →邻接矩阵（查边快）。
#3.题目给的是地图/棋盘：不需要构建图，直接用坐标 + 方向数组进行 DFS。
#4.题目是求组合、排列、数独：这叫搜索树，你只需要定义好“当前选了什么”和“剩下能选什么”，递归下去即可。

#一句话建议： 在算法比赛和面试中，90% 的情况请优先考虑“邻接表”，因为它在时间和空间上最平衡，几乎通杀所有显式图题目。