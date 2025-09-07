import heapq

def solve(src, dest):
    q = [(0, src)]
    distance = [float('inf')]*(no_of_nodes+1)
    ways = [0]*(no_of_nodes+1)
    distance[src] = 0
    ways[src] = 1

    while q:
        dist, node = heapq.heappop(q)
        
        for neighbor, wt in graph[node]:
            new_dist = dist + wt

            # first time im visiting a node with a shortest distance
            if new_dist < distance[neighbor]:
                distance[neighbor] = new_dist
                ways[neighbor] = ways[node]
                heapq.heappush(q, (new_dist, neighbor))

            # next time im visiting this node with some distance
            elif new_dist == distance[neighbor]:
                ways[neighbor] = ways[neighbor] + ways[node]
    
    return distance, ways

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

adj = [(0, 1, 1), (0, 2, 2), (0, 3, 1), (0, 4, 2), 
       (1, 5, 2), (2, 5, 1), (3, 5, 2), (3, 7, 3), 
       (3, 6, 2), (4, 6, 1), (5, 8, 1), (7, 8, 1),
       (6, 8, 1)]

graph, no_of_nodes = construct_graph(adj)
print(graph)

cost, ways = solve(0, 8)
print("shortest cost path: ", cost)
print('all ways from 0 to all nodes: ', ways)
print('no of ways to reach from 0 to 8: ', ways[8])