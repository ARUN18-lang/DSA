def solve(ind, jump):
    if ind >= len(jumps)-1: return jump

    if dp[ind] != -1: return dp[ind]

    min_jumps = float('inf')
    for i in range(1, jumps[ind]+1):
        min_jumps = min(min_jumps, solve(ind+i, jump+1))
        dp[ind] = min_jumps
    return dp[ind]
    

def tabulation(ind, jump):
    dp = [[float('inf')]*(len(jumps)+1) for _ in range(len(jumps)+1)]

    for i in range(len(jumps)+1):
        dp[i][0] = 0
    
    for i in range(len(jumps)):
        for j in range(1, len(jumps)):
            dp[i][j] = min(dp[i][j], dp[ind+i][jump+1])

    return dp

jumps = [1, 2, 4, 1, 1, 3, 2]
dp = [-1]*(len(jumps)+1)
print(solve(0, 0))
print(tabulation(0, 0))