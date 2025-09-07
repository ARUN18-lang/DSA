from collections import deque

def bfs(visited, distance):
    q = deque()

    for i in range(len(matrix)):
        for j in range(len(matrix)):
            if matrix[i][j] == 1:
                q.append([(i, j), 0])
                distance[i][j] = 0
                visited[i][j] = 1

    dir = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    while q:
        node, dist = q.popleft()
        r, c = node

        for dx, dy in dir:
            nr, nc = r + dx, c + dy
            if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] == 0 and not visited[nr][nc]:
                visited[nr][nc] = True
                d = dist + 1
                distance[nr][nc] = d
                q.append([(nr, nc), d])

    return distance

matrix = [[1, 0, 1],
          [1, 1, 0],
          [1, 0, 0]]

rows, cols = len(matrix), len(matrix[0])
distance = [[0]*(cols) for _ in range(rows)]
visited = [[False]*(cols) for _ in range(rows)]
res = bfs(visited, distance)

for i in res:
    print(i)