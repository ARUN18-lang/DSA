def solve(i, j):
    if i == 0:
        return c[i] <= g[j]
    
    assign, not_assign = 0, 0
    if c[i] <= g[j]:
        assign = 1 + solve(i-1, j-1)
    else:
        not_assign = solve(i-1, j)

    return assign + not_assign

c = [1, 5, 3, 3, 4]
g = [4, 2, 1, 2, 1, 3]
c.sort()
g.sort()
print(solve(len(c)-1, len(g)-1))