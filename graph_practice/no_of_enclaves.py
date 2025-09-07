from collections import deque

def bfs(mat):
    q = deque()

    for i in range(len(mat)):
        if mat[0][i] == 1:
            q.append((0, i))
         
        if mat[rows-1][i] == 1:
            q.append((rows-1, i))
        
    for j in range(len(mat[0])):
        if mat[j][0] == 1:
            q.append((j, 0))
        
        if mat[0][cols-1] == 1:
            q.append((0, cols-1))
    
    dir = [(0, 1), (1, 0), (-1, 0), (0, -1)]
    while q:
        node = q.popleft()
        r, c = node

        visited[r][c] = 1
        print(q)
        for dx, dy in dir:
            nr, nc = r + dx, c + dy
            if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc] and mat[nr][nc] != 0:
                visited[nr][nc] = 1
                q.append((nr, nc))
    return visited

            
mat = [[0, 0, 0, 1, 1],
       [0, 0, 1, 1, 0],
       [0, 1, 0, 0, 0], 
       [0, 1, 1, 0, 0],
       [0, 0, 0, 1, 1]]

rows, cols = len(mat), len(mat[0])
visited = [[0]*(cols) for _ in range(rows)]
res = bfs(mat)

ans = []

for i in range(len(visited)):
    print(visited[i])