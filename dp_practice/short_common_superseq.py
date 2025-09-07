def memoize(i, j, dp):
    if i == 0 or j == 0:
        return 0
    if dp[i][j] != -1:
        return dp[i][j]

    if s1[i-1] == s2[j-1]:
        dp[i][j] = 1 + memoize(i-1, j-1, dp)
    else:
        dp[i][j] = max(memoize(i, j-1, dp), memoize(i-1, j, dp))
    return dp[i][j]

def tabulate(n, m):
    dp = [[-1]*(m+1) for _ in range(n+1)]

    for i in range(m+1):
        dp[0][i] = 0
    
    for j in range(n+1):
        dp[j][0] = 0
    
    for i in range(1, n+1):
        for j in range(1, m+1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = 1 + dp[i-1][j-1]
            else:
                dp[i][j] = max(dp[i][j-1], dp[i-1][j])
    return dp[n][m], dp

def findSuperSeq(lcs, n, m):
    return abs(n+m - lcs)

def print_seq(cost, n, m):
    i, j = n, m
    s = ""

    while i > 0 and j > 0:
        if s1[i-1] == s2[j-1]:
            s += s1[i-1]
            i -= 1
            j -= 1
        if cost[i-1][j] > cost[i][j-1]:
            s += s1[i-1]
            i -= 1
        else:
            s += s2[j-1]
            j -= 1
    return s[::-1]

s1 = 'bleed'
s2 = 'blue'
n, m = len(s1), len(s2)
dp = [[-1]*(m+1) for _ in range(n+1)]
lcs = memoize(n, m, dp)  # ans:  ble
print(lcs)
ans, cost = tabulate(n, m)
print(ans, cost)
print('length of shortest common supersequence: ', findSuperSeq(lcs, n, m))
print('shortest common supersequence: ', print_seq(cost, n, m))