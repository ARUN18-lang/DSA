from collections import deque

# we can use heapq also, but the reason for queue is , anyway the path cost is taken as 1 from one cell to nearest cell.
# Hence it should be increasing order. so we can simply the pop the leftmost element which is already a minimum because of increasing order. 
# we are reducing the time complexity from n * log(n) to n
def solve_dijkstra(src, dest, dist):
    r, c = len(m), len(m[0])
    q = deque()
    q.append((src, dist))
    distance = [[float('inf')]*(c) for _ in range(r)]
    distance[src[0]][src[1]] = 0
    
    dir = [(0, 1), (1, 0), (0, -1), (-1, 0)]   # right, down, left, up
    while q:
        rc, dist = q.popleft()

        cur_r, cur_c = rc[0], rc[1]

        if (cur_r, cur_c) == dest:    # we dont need to compute the cost when we reached the destination.
            break

        for x, y in dir:
            nr, nc = x + cur_r, y + cur_c
            if 0 <= nr < r and 0 <= nc < c and m[nr][nc] != 0 and distance[nr][nc] > dist + 1:
                distance[nr][nc] = dist + 1
                q.append(((nr, nc), dist+1))

    return distance


m = [[1, 1, 1, 1],
     [1, 1, 0, 1], 
     [1, 1, 1, 1],
     [1, 1, 0, 0],
     [1, 0, 0, 0]]

src = (0, 1)
dest = (2, 2)
ans = solve_dijkstra(src, dest, 0)

for i in ans:
    print(i)

print('minimum path cost: ', ans[dest[0]][dest[1]])


