from collections import deque

def bfs(start, n, m):
    g = {}
    for i in range(n):
        g[i] = []
    
    for _ in range(m):
        u, v = map(int, input().split())
        if v not in g[u]:
            g[u].append(v)
        if u not in g[v]:
            g[v].append(u)
    
    queue = deque()
    v = [False]* n
    v[0] = True
    ans = []
    queue.append(start)

    while queue:
        node = queue.popleft()
        ans.append(node)
        for i in g[node]:
            if not v[i]:
                v[i] = True
                queue.append(i)
    return ans


n, m = 7, 6
print(bfs(0, n,m))
