def solve(i, j1, j2):
    # out of bound cases
    if j1 < 0 or j1 >= c or j2 < 0 or j2 >= c:
        return float('-inf')

    # destination
    if i == r-1:
        # alice == bob
        if j1 == j2:
            return grid[i][j1]
        # alice != bob
        else:
            return grid[i][j1] + grid[i][j2]
    
    maxi = 0
    #(1 move of alice = 3 of moves of bob) 3 * 3 = 9 moves 
    for dj1 in range(-1, 2):
        for dj2 in range(-1, 2):
            # alice == bob 
            if j1 == j2:
                maxi = max(maxi, grid[i][j2] + solve(i+1, j1+dj1, j2+dj2))
            else:
                maxi = max(maxi, grid[i][j1] + grid[i][j2] + solve(i+1, j1+dj1, j2+dj2))
    return maxi

def memoize(i, j1, j2, dp):
    if j1 < 0 or j1 >= c or j2 < 0 or j2 >= c:
        return float('-inf')

    # destination
    if i == r-1:
        # alice == bob
        if j1 == j2:
            return grid[i][j1]
        # alice != bob
        else:
            return grid[i][j1] + grid[i][j2]
    
    if dp[i][j1][j2] != -1:
        return dp[i][j1][j2]
    
    maxi = 0
    #(1 move of alice = 3 of moves of bob) 3 * 3 = 9 moves 
    for dj1 in range(-1, 2):
        for dj2 in range(-1, 2):
            # alice == bob 
            if j1 == j2:
                maxi = max(maxi, grid[i][j2] + memoize(i+1, j1+dj1, j2+dj2, dp))
            else:
                maxi = max(maxi, grid[i][j1] + grid[i][j2] + memoize(i+1, j1+dj1, j2+dj2, dp))
            dp[i][j1][j2] = maxi
    return dp[i][j1][j2]

    

grid = [[2, 3, 1, 2], [2, 4, 2, 2], [5, 6, 3, 5]]
r, c = len(grid), len(grid[0])
print("maximum sum alice and bob can score: ", solve(0, 0, 3))
dp = [[[-1]*(c) for _ in range(r)] for _ in range(r)]
print("memoization :",memoize(0, 0, 3, dp))