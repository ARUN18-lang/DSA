def solve(ind1, ind2):
    if ind1 == 0 or ind2 == 0:
        return 1
    if ind1 < 0 or ind2 < 0 or grid[ind1][ind2] == -1:
        return 0

    up = solve(ind1-1, ind2)
    left = solve(ind1, ind2-1)

    return up + left

grid = [[0, 0, 0], [0, -1, 0], [0, 0, 0]]
r, c = len(grid), len(grid[0])
print(solve(r-1, c-1))