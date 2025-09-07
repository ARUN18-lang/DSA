def solve(nums):
    maxi = float('-inf')

    for i in range(len(nums)-2):
        j = i
        rob = 0
        while j <= len(nums)-1:
            rob = rob + nums[j]
            if j >= len(nums): 
                break
            else:
                j = j + 2
            maxi = max(maxi, rob)
    return maxi

def rob(ind):
    if ind > len(nums)-1:
        return 0 
    if ind == len(nums)-1:
        return nums[ind]

    take = nums[ind] + rob(ind+2) 
    not_take = rob(ind+1)  
    return max(take, not_take)

def memoize(ind, dp):
    if ind > len(nums)-1:
        return 0

    if ind == len(nums)-1:
        return nums[ind]
    
    if dp[ind] != -1:
        return dp[ind]

    take = nums[ind] + memoize(ind+2, dp)
    not_take = memoize(ind+1, dp)
    dp[ind] = max(take, not_take)
    return dp[ind]

def tabulate(ind):
    dp = [-1]*(len(nums))
    dp[0] = nums[ind]

    for i in range(2, len(nums)):
        take = nums[i-1] + dp[i-2]
        not_take = dp[i-1]
        dp[i] = max(take, not_take)
    return dp[len(nums)-1]

nums = [2, 7, 9, 3, 1]
print(solve(nums))
print(rob(0))
print(memoize(0, dp=[-1]*(len(nums)+1)))
print(tabulate(0))