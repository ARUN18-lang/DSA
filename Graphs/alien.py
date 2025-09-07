def topo_dfs(node, visited, ans):
    visited[node] = True

    for neighbor in graph[node]:
        if neighbor == 'a': neighbor = 0
        if neighbor == 'b': neighbor = 1
        if neighbor == 'c': neighbor = 2
        if neighbor == 'd': neighbor = 3
        if not visited[neighbor]:
            topo_dfs(neighbor, visited, ans)
    
    ans.append(node)
    



def construct_graph(s, k):
    g = {}
    for i in range(97, 97+k):
        g[chr(i)] = []
    print(g)
    for i in range(len(s)-1):
        s1, s2 = s[i], s[i+1]
        p1, p2 = 0, 0
        while p1 < len(s1) or p2 < len(s2):
            if s1[p1] == s2[p2]:
                p1 += 1
                p2 += 1
            else:
                g[s1[p1]].append(s2[p2])
                break
    return g

s = ['baa', 'abcd', 'abca', 'cab', 'cad']
k = 4   # first four alphabets

graph = construct_graph(s, k)

visited = [False]*(k)
ans = []

for node, neighbor in graph.items():
    if node == 'a': node = 0
    if node == 'b': node = 1
    if node == 'c': node = 2
    if node == 'd': node = 3
    if not visited[node]:
        topo_dfs(node, visited, ans)
        print(ans)