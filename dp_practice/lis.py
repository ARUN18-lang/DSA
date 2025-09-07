def solve(ind, prev):
    if ind == len(nums):
        return 0
    
    not_take = 0 + solve(ind+1, prev)
    take = 0
    if nums[ind] >= prev:
        take = 1 + solve(ind+1, nums[ind])
    
    return max(take, not_take)

def memoize(ind, prev, dp):
    if ind == len(nums):
        return 0
    
    if dp[ind][prev+1] != -1:
        return dp[ind][prev+1]
    
    take = 0
    if nums[ind] > prev:
        take = 1 + solve(ind+1, nums[ind])
    not_take = 0 + solve(ind+1, prev)
    dp[ind][prev+1] = max(take, not_take)
    return dp[ind][prev+1]


nums = [10, 9, 2, 5, 3, 7, 10, 18]
print(solve(0, float('-inf')))
dp = [[-1]*(len(nums)+1) for _ in range(len(nums)+1)]
print(memoize(0, -1, dp))