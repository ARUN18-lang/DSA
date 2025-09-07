def dfs(node, visited, path):
    visited[node] = True
    path.append(node)

    for neighbor in graph[node]:
        if not visited[neighbor]:
            dfs(neighbor, visited, path)
        
    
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

adj = [(1, 2), (1, 3), (2, 5), (2, 6)]
graph = construct_graph(adj)
print(graph)
no_of_nodes = max([max(n1, n2) for n1, n2 in adj])
visited = [False]*(no_of_nodes+1)
path = []
dfs(1, visited, path)
print(path)