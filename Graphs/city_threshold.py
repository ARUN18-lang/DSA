import heapq

def solve(src, adj, thresh, dist):
    no_of_nodes = max([max(n1, n2) for n1, n2, wt in adj])
    distance = [float('inf')]*(no_of_nodes+1)
    distance[src] = 0
    q = [(src, dist)]
    while q:
        node, dist = heapq.heappop(q)
        
        for neighbor, wt in graph[node]:
            if distance[neighbor] > dist + wt and dist + wt <= thresh:
                distance[neighbor] = dist + wt
                heapq.heappush(q, (neighbor, (dist+wt)))

    return distance
 
def solve_using_floyd(adj):
    no_of_nodes = max([max(n1, n2) for n1, n2, wt in adj])
    m = [[float('inf')]*(no_of_nodes+1) for _ in range(no_of_nodes+1)]

    for i in range(len(m)):
        m[i][i] = 0

    for u, v, wt in adj:
        m[u][v] = wt
        m[v][u] = wt
    #print(m)
    cost = [row[:] for row in m]    # deep copy of 2D matrix

    for via in range(len(cost)):
        for src in range(len(cost)):
            for dest in range(len(cost)):
                if cost[src][via] != float('inf') and cost[via][dest] != float('inf'):
                    cost[src][dest] = min(cost[src][dest], cost[src][via]+cost[via][dest])
    return cost


def construct_graph(adj):
    g = {}

    for node in adj:
        if node[0] not in g:
            g[node[0]] = []
        if node[1] not in g:
            g[node[1]] = []
        if (node[1], node[2]) not in g[node[0]]:
            g[node[0]].append((node[1], node[2]))
        if (node[0], node[2]) not in g[node[1]]:
            g[node[1]].append((node[0], node[2]))
    return g

adj = [(0, 1, 3), (1, 2, 1), (1, 3, 4), (2, 3, 1)]
graph = construct_graph(adj)
print(graph)

dist = []
cities = {}

for src in range(len(adj)):
    distance = solve(src, adj, 4, 0)
    dist.append(distance)
    if src not in cities:
        cities[src] = []

for node in range(len(dist)):
    for neighbor in range(len(dist[node])):
        if dist[node][neighbor] != float('inf') and dist[node][neighbor] != 0:
            cities[node].append(neighbor)

print(dist)
print(cities)

mini = float('inf')
ans = []
for k, v in cities.items():
    if len(v) <= mini:
        mini = len(v)
        ans.append(k)

print("city with least no of neighbors under the threshold : ", max(ans))


# floyd undirected graph, multi source path

adj1 = [(0, 1, 3), (1, 2, 1), (1, 3, 4), (2, 3, 1)]
floyd_paths = solve_using_floyd(adj1)

for i in floyd_paths:
    print(i)
    
mini = float('inf')
c = 0
thresh = 4
for i in range(len(floyd_paths)):
    cnt = 0
    for j in range(len(floyd_paths)):
        if i == j:
            continue
        if floyd_paths[i][j] <= thresh:
            cnt += 1
    mini = min(mini, cnt)
    c = i
print("city with least no of neighbors under the threshold (floyd): ", c)


        


