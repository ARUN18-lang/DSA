def solve(ind, buy):
    if ind == len(prices):
        return 0
    
    profit = 0
    if buy:
        profit = max(
            -prices[ind] + solve(ind+1, 0), # buy
            0 + solve(ind+1, 1)             # skip
        )
    else:
        profit = max(
            prices[ind] + solve(ind+1, 1),  # sell
            0 + solve(ind+1, 0)             # skip
        )
    return profit

def memoize(ind, buy, dp):
    if ind == len(prices):
        return 0
    
    if dp[ind][buy] != -1:
        return dp[ind][buy]
    
    profit = 0
    if buy:
        profit = max(
            -prices[ind] + memoize(ind+1, 0, dp),
            0 + memoize(ind+1, 1, dp)
        )
    else:
        profit = max(
            prices[ind] + memoize(ind+1, 1, dp),
            0 + memoize(ind+1, 0, dp)
        )
    dp[ind][buy] = profit
    return dp[ind][buy]


prices = [7, 1, 5, 3, 6, 4]
print("maximum profit: ", solve(0, 1))
dp = [[-1]*(2) for _ in range(len(prices))]
print("memoization: ", memoize(0, 1, dp))