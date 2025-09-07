def solve(ind1, ind2):
    if ind1 == 0 and ind2 == 0:
        return grid[ind1][ind2]
        
    if ind1 < 0 or ind2 < 0:
        return float('inf')

    up = grid[ind1][ind2] + solve(ind1-1, ind2)
    left = grid[ind1][ind2] + solve(ind1, ind2-1)

    return min(up, left)

grid = [[1,3,1],[1,5,1],[4,2,1]]
r, c = len(grid), len(grid[0])
print(solve(r-1, c-1))
