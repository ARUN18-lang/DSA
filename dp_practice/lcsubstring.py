def solve(i, j):
    if i == 0 or j == 0:
        return 0
    if i > 0 and j < 0:
        return 0
    
    if s1[i-1] == s2[j-1]:
        return 1 + solve(i-1, j-1)
    else:
        return 0 + solve(i, j-1)

def memoize(i, j, dp):
    if i == 0 or j == 0:
        return 0
    
    if i < 0 and j > 0:
        return 0
        
    if dp[i][j] != -1:
        return dp[i][j]

    if s1[i-1] == s2[j-1]:
        dp[i][j] = 1 + memoize(i-1, j-1, dp)
    else:
        dp[i][j] = 0 + memoize(i, j-1, dp)
    return dp[i][j]

def tabulate(n, m):
    dp = [[-1]*(m+1) for _ in range(n+1)]

    for i in range(n+1):
        dp[0][i] = 0

    for j in range(m+1):
        dp[j][0] = 0
    
    for i in range(1, n+1):
        for j in range(1, m+1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = 1 + dp[i-1][j-1]
            else:
                dp[i][j] = 0 + dp[i][j-1]
    return dp[n][m], dp

def print_sequence(cost):
    i, j = len(s1), len(s2)
    s = ""
    while i > 0 and j > 0:
        if s1[i-1] == s2[j-1]:
            s += s1[i-1]
            i -= 1
            j -= 1
        else:
            j -= 1

    return s[::-1]

s1 = 'abcjk'
s2 = 'acjkp'
n, m = len(s1), len(s2)
print(solve(n, m))
dp = [[-1]*(m+1) for _ in range(n+1)]
print(memoize(n, m, dp))
ans, cost = tabulate(n, m)
print(ans, cost)
print(print_sequence(cost))