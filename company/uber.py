from collections import deque
import heapq

def dijkstra(src, dest):
    distance = [float('inf')]*(n+1)
    distance[src] = 0
    q = deque([(src, 0)])

    while q:
        node, dist = q.popleft()

        if node == dest:
            return dist

        for neighbor, wt in graph[node]:
            new_dist = dist + wt
            if new_dist < distance[neighbor]:
                distance[neighbor] = new_dist
                q.append((neighbor, new_dist))


def construct_graph(adj):
    g = {}
    for u, v, wt in adj:
        if u not in g:
            g[u] = []
        if v not in g:
            g[v] = []
        
        g[u].append((v, wt))
        g[v].append((u, wt))
    return g

n = 5
adj = [(1, 2, 9), (1, 5, 4), (2, 3, 11), (3, 5, 10), (3, 4, 6), (5, 4, 1)]
x, y = 2, 3
graph = construct_graph(adj)
print(graph)

cost1 = dijkstra(1, x)
cost2 = dijkstra(x, y)
cost3 = dijkstra(y, 4)
cost4 = dijkstra(4, n)

print("cost: ", cost1+cost2+cost3+cost4)