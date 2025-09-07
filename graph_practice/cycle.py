from collections import deque

def dfs(node, visited):
    visited[node] = True
    parent = node
    for neighbor in graph[node]:
        if not visited[neighbor]:
            dfs(neighbor, visited)

        if visited[neighbor] and neighbor != parent:
            return True  # cycle detected
    return False   # no cycle

def bfs(src):
    q = deque()
    q.append((src, -1))
    visited = [False]*(no_of_nodes+1)
    visited[src] = True

    while q:
        node, parent = q.popleft()

        for neighbor in graph[node]:
            if not visited[neighbor]:
                visited[neighbor] = True
                q.append((neighbor, node))

            if visited[neighbor] and neighbor != parent:
                return True
    return False


def construct_graph(adj):
    g = {}
    for u, v in adj:
        if u not in g:
            g[u] = []
        if v not in g:
            g[v] = []
        g[u].append(v)
        g[v].append(u)
    return g

adj = [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]
graph = construct_graph(adj)
no_of_nodes = max([max(n1, n2) for n1, n2 in adj])
visited = [False]*(no_of_nodes+1)
if dfs(1, visited):
    print('cycle detected')
else:
    print('no cycle')

if bfs(1):
    print('cycle')
else:
    print('no cycle')