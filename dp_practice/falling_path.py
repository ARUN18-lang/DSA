def solve(ind1, ind2): 
    if ind2 < 0 or ind2 >= c: return float('-inf')
    if ind1 == 0: 
        return grid[ind1][ind2]

    up = grid[ind1][ind2] + solve(ind1-1, ind2)
    left = grid[ind1][ind2] + solve(ind1-1, ind2-1)
    right = grid[ind1][ind2] + solve(ind1-1, ind2+1)

    return max(up, left, right)

def memoize(ind1, ind2, dp):
    if ind2 < 0 or ind2 >= c: return float('-inf')
    if ind1 == 0: 
        return grid[ind1][ind2]
    
    if dp[ind1][ind2] != -1:
        return dp[ind1][ind2]

    up = grid[ind1][ind2] + solve(ind1-1, ind2)
    left = grid[ind1][ind2] + solve(ind1-1, ind2-1)
    right = grid[ind1][ind2] + solve(ind1-1, ind2+1)

    dp[ind1][ind2] = max(up, left, right)

    return dp[ind1][ind2]

def tabulate(grid):
    dp = [[-1]*(c) for _ in range(r)]

    for col in range(c):
        dp[0][col] = grid[0][col]
    
    for i in range(1, r):
        for j in range(1, c):
            up = grid[i][j] + dp[i-1][j]
            if j >= 0: left = grid[i][j] + dp[i-1][j-1]
            if j < c-1: right = grid[i][j] + dp[i-1][j+1]
            dp[i][j] = max(up, left, right)

    return dp[r-1][c-1], dp

def print_path(cost, path):
    max_num = 0
    for i in range(len(cost)):
        if max(cost[i]) > max_num:
            max_num = max(cost[i])
            row, col = i, cost[i].index(max_num)
            path.append((grid[row][col]))
    return path
          
 

grid = [[1, 100, 20], [9, 12, 6], [10, 8, 15]]
r, c = len(grid), len(grid[0])
maxi = float('-inf')
for j in range(c):
    maxi = max(maxi, solve(r-1, j))
print('maximum path sum :', maxi)

maxi_sum = float('-inf')
for col in range(c):
    maxi_sum = max(maxi_sum, memoize(r-1, col, dp=[[-1]*(c) for _ in range(r)]))
print("dp maximum path sum: ", maxi_sum)

maxisum, cost = tabulate(grid)
print("tabulation maximum path sum: ", tabulate(grid))
path = []
print("maximum sum path: ", print_path(cost, path))