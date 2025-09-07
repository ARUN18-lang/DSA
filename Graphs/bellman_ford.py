def bellman(src, adj, path):
    no_of_nodes = max([max(node1, node2) for node1, node2, wt in adj])
    iter = len(adj)
    distance = [float('inf')]*(no_of_nodes+1)
    distance[src] = 0
    parent = [-1]*(no_of_nodes+1)
    path[src].append(0)
    while iter != 0:
        for u, v, wt in adj:
            if distance[u] != float('inf') and distance[u] + wt < distance[v]:
                distance[v] = distance[u] + wt
                parent[v] = u
                path[v].append(u)
        iter -= 1
    return distance, parent, path
    

#adj = [(1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1)]
#adj = [(0, 1, 9)]
adj = [[0, 1, 4], [0, 2, 4], [1, 0, 4], [1, 2, 2], [2, 0, 4], [2, 1, 2], [2, 3, 3], [2, 5, 6], [2, 4, 1],
       [3, 2, 3], [3, 5, 2], [4, 2, 1], [4, 5, 3], [5, 3, 2], [5, 2, 6], [5, 4, 3]]
src = 0
path = {}

for u, v, wt in adj:
    if u not in path:
        path[u] = []


print(bellman(src, adj, path))