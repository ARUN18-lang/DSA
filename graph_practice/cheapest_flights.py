import heapq

def dijkstra(src, dest, k):
    q = [(k, src, 0)]
    distance = [float('inf')]*(no_of_nodes+1)
    distance[src] = 0

    while q:
        stops, node, dist = heapq.heappop(q)

        if stops > k+2:
            break

        if node == dest:
            return distance, stops

        for neighbor, wt in graph[node]:
            new_dist = dist + wt
            if new_dist < distance[neighbor]:
                distance[neighbor] = new_dist
                stops = stops + 1
                heapq.heappush(q, (stops, neighbor, new_dist))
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

adj = [(0, 1, 5), (0, 3, 2), (3, 1, 2), (1, 4, 1), (1, 2, 5), (4, 2, 1)]
graph, no_of_nodes = construct_graph(adj)
print(graph)
k = 2

cost = dijkstra(0, 2, k)
print("cheapost cost within k stops: ", cost[2])