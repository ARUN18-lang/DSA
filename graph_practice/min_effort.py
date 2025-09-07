import heapq

def dijkstra(r, c):
    rows, cols = len(mat), len(mat[0])
    distance = [[float('inf')]*(cols) for _ in range(rows)]
    print(distance)
    q = [(r, c, 0)]
    distance[r][c] = 0

    dir = [(0, 1), (1, 0), (-1, 0), (0, -1)]

    while q:
        curr_r, curr_c, diff = heapq.heappop(q)

        for dx, dy in dir:
            nr, nc = curr_r + dx, curr_c + dy
            if 0 <= nr < rows and 0 <= nc < cols:
                new_diff = abs(mat[curr_r][curr_c] - mat[nr][nc])
                effort = max(diff, new_diff)
                if effort < distance[nr][nc]:
                    distance[nr][nc] = effort
                    heapq.heappush(q, (nr, nc, new_diff))

    return distance, new_diff

mat = [[1, 2, 2], 
       [3, 6, 2],
       [5, 3, 5]]

print(dijkstra(0, 0))