from collections import deque

def find_order_topo(node, visited, path):
    visited[node] = True

    for neighbor, wt in graph[node]:
        if not visited[neighbor]:
            find_order_topo(neighbor, visited, path)

    path.append(node)

def shortest_path(src, topo_path, graph):
    distance = [float('inf')]*(no_of_nodes+1)
    distance[src] = 0

    while topo_path:
        node = topo_path.pop()

        for neighbor, wt in graph[node]:
            if distance[neighbor] > distance[node] + wt:
                distance[neighbor] = distance[node] + wt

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
    return g, maxi


adj = [(6, 4, 2), (6, 5, 3), (5, 4, 1), (4, 0, 3), (4, 2, 1), (0, 1, 2), (2, 3, 3), (1, 3, 1)]
graph, no_of_nodes = construct_graph(adj)
print(graph)
path = []
visited = [False]*(no_of_nodes+1)

for u in range(no_of_nodes+1):
    if not visited[u]:
        find_order_topo(u, visited, path)
    

print('path', path)

src = 6
print("shortest path : ",shortest_path(src, path, graph))



