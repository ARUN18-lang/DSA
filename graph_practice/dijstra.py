import heapq
from collections import deque

def dijkstra(src):
    distance = [float('inf')]*(no_of_nodes+1)
    q = deque()
    q.append((src, 0))
    distance[src] = 0

    while q:
        node, dist = q.popleft()

        for neighbor, wt in graph[node]:
            new_dist = dist + wt
            if distance[neighbor] > new_dist:
                distance[neighbor] = new_dist
                q.append((neighbor, new_dist))
    return distance

def using_minheap(src):
    distance = [float('inf')]*(no_of_nodes+1)
    q = [(src, 0)]
    distance[src] = 0

    while q:
        node, dist = heapq.heappop(q)
        
        for neighbor, wt in graph[node]:
            if dist > dist + wt:
                continue

            new_dist = dist + wt
            if distance[neighbor] > new_dist:
                parent[neighbor] = node
                distance[neighbor] = new_dist
                heapq.heappush(q, (neighbor, new_dist))
    return distance

def construct_graph(adj):
    g = {}
    maxi = float('-inf')
    for u, v, wt in adj:
        if u not in g:
            g[u] = []
        if v not in g:
            g[v] = []
        maxi = max(maxi, max(u, v))
        g[u].append((v, wt))
        g[v].append((u, wt))
    return g, maxi


adj = [(6, 4, 2), (6, 5, 3), (5, 4, 1), (4, 0, 3), (4, 2, 1), (0, 1, 2), (2, 3, 3), (1, 3, 1)]
graph, no_of_nodes = construct_graph(adj)
print(graph)

parent = [-1]*(no_of_nodes+1)
print(parent)
print("shortest path in undirected graph : ", dijkstra(6))
print("shortest path in undirected graph : ", using_minheap(6))

src, target = 6, 2
ans = []
curr = target
while curr != -1:
    ans.append(curr)
    curr = parent[curr]
print("shortest path: ", ans)

