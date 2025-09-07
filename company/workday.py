def solve(ind, path, ans, length):
    if ind > len(s):
        return 0
    
    if ind == len(s):
        ans.append(path[:])
        return 

    path.append(s[ind])
    solve(ind+1, path, ans, length)
    path.pop()
    solve(ind+1, path, ans, length)

s = "dbca"
path, ans = [], []
length_factor = 0
solve(0, path, ans, length_factor)
print(ans)