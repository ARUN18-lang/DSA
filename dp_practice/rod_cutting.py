def solve(ind, target):
    if ind == 0:
        return target*prices[0]
    
    not_take = 0 + solve(ind-1, target)
    take = 0
    length = ind+1
    if length <= target:
        take = prices[ind] + solve(ind, target-length)
    return max(take, not_take)

def memoize(ind, target, dp):
    if ind == 0:
        return target*prices[0]
    
    if dp[ind][target] != -1: 
        return dp[ind][target]

    not_take = 0 + memoize(ind-1, target, dp)
    take = 0
    length = ind + 1
    if length <= target:
        take = prices[ind] + memoize(ind, target-length, dp)
    
    dp[ind][target] = max(take, not_take)
    return dp[ind][target]


def tabulate(n):
    dp = [[-1]*(n+1) for _ in range(len(prices))]

    for i in range(n+1):
        dp[0][i] = (i*prices[0])
    
    for i in range(1, len(prices)):
        for j in range(1, n+1):
            not_take = 0 + dp[i-1][j]
            take = 0
            length = i+1
            if length <= j:
                take = prices[i] + dp[i][j-length]
            dp[i][j] = max(take, not_take)

    return dp[n-1][len(prices)]   


n = 5
prices = [2, 5, 7, 8, 10]
lengths = [i for i in range(n)]
print("maximum price :", solve(n-1, n))
dp = [[-1]*(n+1) for _ in range(len(prices))]
print("memoization: ", memoize(n-1, n, dp))
print("tabulation: ", tabulate(n))