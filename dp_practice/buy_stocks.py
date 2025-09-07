def solve(ind, buy, cap):
    if cap == 0:
        return 0
    
    if ind == len(prices):
        return 0
    
    profit = 0
    if buy:
        profit = max(
            -prices[ind] + solve(ind+1, 0, cap), # buy
            0 + solve(ind+1, 1, cap)             # skip
        )
    else:
        profit = max(
            prices[ind] + solve(ind+1, 1, cap-1),  # sell
            0 + solve(ind+1, 0, cap)             # skip
        )
    return profit

def memoize(ind, transactions, dp):    
    if ind == len(prices) or transactions == 4:
        return 0
    
    if dp[ind][transactions] != -1:
        return dp[ind][transactions]
    
    profit = 0
    if transactions % 2 == 0:
        profit = max(
            -prices[ind] + memoize(ind+1, transactions+1, dp),
            0 + memoize(ind+1, transactions, dp)
        )
    else:
        profit = max(
            prices[ind] + memoize(ind+1, transactions+1, dp),
            0 + memoize(ind+1, transactions, dp)
        )
    dp[ind][transactions] = profit
    return dp[ind][transactions]


prices = [7, 1, 5, 3, 6, 4]
cap = 2
print("maximum profit: ", solve(0, 1, cap))
dp = [[-1]*(2*cap) for _ in range(len(prices))]
print("memoization: ", memoize(0, 0, dp))