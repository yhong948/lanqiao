from collections import deque

def bfs(graph, start):
    visited = set()      # 记录已访问的节点
    queue = deque([start]) # 使用双端队列作为队列
    visited.add(start)

    while queue:
        vertex = queue.popleft() # 弹出最左侧（最先进入）的元素
        print(vertex, end=" ")   # 处理节点

        for neighbor in graph[vertex]: # 遍历邻居
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

# 邻接表表示图
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'D'],
    'D': ['B', 'C', 'E'],
    'E': ['D']
}

print("BFS 遍历结果:")
bfs(graph, 'A')