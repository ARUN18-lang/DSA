def dfs(node, visited, pathvisited, safe):
    visited[node] = True
    pathvisited[node] = True

    for neighbor in graph[node]:
        if not visited[neighbor]:
            if dfs(neighbor, visited, pathvisited, safe):
                return True
        
        elif visited[neighbor] and pathvisited[neighbor]:
            return True

        
    pathvisited[node] = False
    safe.append(node)
    return False
        
def construct_graph(adj):
    g = {}
    for u, v in adj:
        if u not in g:
            g[u] = []
        if v not in g:
            g[v] = []
        g[u].append(v)
    return g

adj = [(1, 2), (2, 4), (4, 3), (3, 1), (4, 5)]
graph = construct_graph(adj)
print(graph)
no_of_nodes = max([max(n1, n2) for n1, n2 in adj])
visited = [False]*(no_of_nodes+1)
pathvisited = [False]*(no_of_nodes+1)

safe = []
for u in range(1, no_of_nodes+1):
    if not visited[u]:
        if dfs(u, visited, pathvisited, safe):
            print('cycle')


print("safe state: ", safe)