def dfs(node, visited, path):
    if node not in visited:
        visited.append(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(neighbor, visited, path)
    
    path.append(node)
    return path

def construct_graph(words): 
    g = {}

    for i in range(len(words)-1):
        word1 = words[i]
        word2 = words[i+1]
        min_len = min(len(word1), len(word2))

        i, j = 0, 0
        while i < min_len and j < min_len:
            if word1[i] == word2[j]:
                i += 1
                j += 1
            elif word1[i] != word2[j]:
                if word1[i] not in g:
                    g[word1[i]] = []
                if word2[j] not in g:
                    g[word2[j]] = []

                g[word1[i]].append(word2[j])
                break
    return g


words = ['baa', 'abcd', 'abca', 'cab', 'cad']
graph = construct_graph(words)
print(graph)

visited = []
path = []
dfs('b', visited, path)
print("alien dictionary: ", path[::-1])