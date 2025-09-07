from collections import deque

def bfs(matrix):
    q = deque()
    rows, cols = len(matrix), len(matrix[0])
    visited = [[0]*(cols) for _ in range(rows)]
    
    for i in range(len(matrix)):
        for j in range(len(matrix)):
            if matrix[i][j] == 2:
                visited[i][j] = 2
                q.append((i, j, 0))

    dir = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    t = 0
    while q:
        r, c, time = q.popleft()

        for dx, dy in dir:
            nr, nc = r + dx, c + dy
            if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc] and visited[nr][nc] != 2 and matrix[nr][nc] != 0:
                visited[nr][nc] = 1
                t = time + 1
                q.append((nr, nc, t))
    return t, visited

matrix = [[0, 1, 2],
          [0, 1, 2],
          [2, 1, 1]]
time, visited = bfs(matrix)

for i in range(len(visited)):
    for j in range(len(visited)):
        if visited[i][j] != 0 and visited[i][j] != 2:
            visited[i][j] = 2
print("time taken: ", time)
print('rotted matrix: ', visited)

