import heapq

def MST(src, graph):

    # wt, node, parent
    q = [(0, src, -1)]
    visited = [False]*(no_of_nodes+1)
    MST = []
    sum = 0

    while q:
        wt, node, parent = heapq.heappop(q)
        
        if visited[node]: continue
        visited[node] = True

        if parent != -1:
            sum = sum + wt
            MST.append((parent, node))

        for neighbor, wt in graph[node]:
            if not visited[neighbor]:
                heapq.heappush(q, (wt, neighbor, node))
            
    return MST, sum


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

adj = [(0, 1, 2), (0, 2, 1), (2, 1, 1), (2, 4, 2), (2, 3, 2), (4, 3, 1)]
graph, no_of_nodes = construct_graph(adj)
print(graph)

mst, sum = MST(0, graph)
print('minimum spanning tree: ', mst)
print('sum: ', sum)