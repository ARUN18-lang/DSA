def solve_min(ind1, ind2):
    if ind1 == r-1:
        return grid[ind1][ind2]

    down = grid[ind1][ind2] + solve_min(ind1+1, ind2)
    right = grid[ind1][ind2] + solve_min(ind1+1, ind2+1)

    return min(down, right)

def solve_max(ind1, ind2):
    if ind1 == r-1:
        return grid[ind1][ind2]

    down = grid[ind1][ind2] + solve_max(ind1+1, ind2)
    right = grid[ind1][ind2] + solve_max(ind1+1, ind2+1)

    return max(down, right)

def memoize(ind1, ind2, dp):
    if ind1 == r-1:
        return grid[ind1][ind2]
    
    if dp[ind1][ind2] != -1:
        return dp[ind1][ind2]

    down = grid[ind1][ind2] + memoize(ind1+1, ind2, dp)
    right = grid[ind1][ind2] + memoize(ind1+1, ind2+1, dp)
    dp[ind1][ind2] = max(down, right)

    return dp[ind1][ind2]

def tabulate(grid):
    dp=[[-1]*(i+1) for i in range(len(grid))]
    
    for i in range(len(grid)):
        dp[r-1][i] = grid[r-1][i]

    for i in range(r-2, -1, -1):
        for j in range(i+1):
            down = grid[i][j] + dp[i+1][j]
            right = grid[i][j] + dp[i+1][j+1]
            dp[i][j] = max(down, right)
    return dp[0][0]

grid = [[1], [2, 3], [3, 6, 7], [8, 9, 6, 10]]
r, c = len(grid), len(grid[0])
print("minimum sum: ", solve_min(0, 0))
print("maximum sum: ", solve_max(0, 0))
dp=[[-1]*(i+1) for i in range(len(grid))]
print("dp maximum sum: ", memoize(0, 0, dp))
print("dp tabulation: ", tabulate(grid))