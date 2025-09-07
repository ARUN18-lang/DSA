def solve(ind, target):
    if ind == 0:
        return arr[0] == target
    
    if target == 0:
        return 1
    
    take = solve(ind-1, target-arr[ind])
    not_take = solve(ind-1, target)

    return take + not_take


arr = [1, 2, 3, 4]
t = 4
n = len(arr)
print(solve(n-1, t))