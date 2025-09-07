def solve(ind, target):
    if ind < 0 or target < 0:
        return False
    if ind == 0:
        return arr[0] == target
    
    if target == 0:
        return True
    
    take = solve(ind, target-arr[ind])
    not_take = solve(ind-1, target)

    return take or not_take

def count_subsets(ind, target):
    if ind < 0 or target < 0:
        return 0

    if ind == 0: return arr[0] == target

    if target == 0:
        return 1

    take = count_subsets(ind, target-arr[ind])
    not_take = count_subsets(ind-1, target)
    
    return take + not_take

def memoize(ind, target, dp):
    if ind < 0 or target < 0:
        return 0
    
    if target == 0:
        return 1
    
    if ind == 0:
        return arr[0] == target
    
    if dp[ind][target] != -1:
        return dp[ind][target]
    
    take = memoize(ind, target-arr[ind], dp)
    not_take = memoize(ind-1, target, dp)
    dp[ind][target] = take + not_take
    return dp[ind][target]

def boolmemoize(ind, target, dp):
    if ind < 0 or target < 0:
        return False
    
    if target == 0:
        return True
    
    if ind == 0:
        return arr[0] == target
    
    if dp[ind][target] != -1:
        return dp[ind][target]
    
    take = boolmemoize(ind, target-arr[ind], dp)
    not_take = boolmemoize(ind-1, target, dp)
    dp[ind][target] = take or not_take
    return dp[ind][target]

def tabulate(arr, target):
    dp = [[-1]*(k+1) for _ in range(len(arr))]
    
    for i in range(len(arr)):
        dp[i][0] = True
    
    for j in range(k+1):
        dp[0][j] = True
    
    for i in range(1, len(arr)):
        for j in range(1, k+1):
            take = False
            if arr[i] <= j:
                take = dp[i-1][j-arr[i]]
            not_take = dp[i-1][j]
            dp[i][j] = take or not_take
    return dp[len(arr)-1][target-1]


arr = [1, 3, 2]
k = 5
print("target found : ",solve(len(arr)-1, k))
print("no of subsets equals k: ", count_subsets(len(arr)-1, k))
dp = [[-1]*(k+1) for _ in range(len(arr))]
print("memoization: ", memoize(len(arr)-1, k, dp))
dp1 = [[-1]*(k+1) for _ in range(len(arr))]
print('boolean memoization: ', boolmemoize(len(arr)-1, k, dp1))
print(tabulate(arr, k))