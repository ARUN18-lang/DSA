def solve(ind1, ind2):
    if ind1 == 0 and ind2 == 0:
        return 1

    if ind1 < 0 or ind2 < 0:
        return 0

    up = solve(ind1-1, ind2)
    left = solve(ind1, ind2-1)
    return up + left

grid = [[0,3,1],[1,5,1],[4,2,1]] 
r, c = len(grid), len(grid[0])
print(solve(r-1, c-1))