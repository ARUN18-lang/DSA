from collections import deque

def bfs(start, g):
    q = deque([start])
    visited = [False]*len(g)
    visited[start] = True
    color = [-1]*len(g)  
    color[start] = 0      # 0->black, 1->white
    while q:
        node = q.pop()
        for i in g[node]:
            if not visited[i]:
                q.append(i)
                visited[i] = True
                if color[i-1] == 0: color[i] = 1
                elif color[i-1] == 1: color[i] = 0
                if color[i-1] == color[i]:
                    return False
            if color[i] == color[i-1]: return False
    return visited, color


def dfs(node, g, visited, color, curr_color):
    visited[node] = True
    color[node] = curr_color

    for neighbor in g[node]:
        if not visited[neighbor]:
            #visited[neighbor] = True
            dfs(neighbor, g, visited, color, 1-curr_color)
        elif color[neighbor] == color[node]:
            return False
    return True

    
def solve(m):
    r, c = len(m), len(m[0])
    g = {}
    for i in range(r):
        g[i] = []
    
    for i in range(r):
        for j in range(c):
            if m[i][j] == 1:
                if j not in g[i]:
                    g[i].append(j)
    
    #visited, color = bfs(0, g)
    #for i in color:
        #if i == -1: return False
    #return True
    visited = [False]*len(g)
    color = [-1]*len(g)
    curr_color = 0
    return dfs(0, g, visited, color, curr_color)



m = [[0, 1, 0, 0, 0, 0],
     [1, 0, 1, 1, 0, 0],
     [0, 1, 0, 1, 0, 0],
     [0, 0, 1, 0, 1, 1],
     [0, 0, 0, 1, 0, 0],
     [0, 1, 0, 1, 0, 0]]


print(solve(m))