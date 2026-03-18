def main():
    n=int(input())
    maze=[]
    for i in range(n):
        arr=list(map(int,input().split()))
        maze.append(arr)
    x1,y1,x2,y2=map(int,input().split())

    #8个方向
    directions=[(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1),(0,-1),(-1,1)]

    # stack 存 [行, 列]
    stack=[[x1,y1]]
    visited=[[False]*n for _ in range(n)]
    visited[x1][y1]=True

    found=False
    while stack:
        cur=stack[-1]
        r,c=cur[0],cur[1]
        if r==x2 and c==y2:   #已到终点
            found=True
            break

        moved=False
        for i in range(8):
            dr,dc=directions[i][0],directions[i][1]
            nr,nc=r+dr,c+dc
            if 0<=nr<n and 0<=nc<n and maze[nr][nc]==0 and not visited[nr][nc]:
                visited[nr][nc]=True
                stack.append([nr,nc])
                moved=True
                break

        if not moved:
            stack.pop()

    if found:
        path=[]
        while stack:
            p = stack.pop()
            path.append(f"{p[0]} {p[1]}")
        print(";".join(path) + ";")

if __name__=='__main__':
    main()
