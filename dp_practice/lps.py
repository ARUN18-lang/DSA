

def solve(i, j):
    if i < 0 and j > 0:
        return 0
    if i == 0 and j == 0:
        return 1

    
    match, not_match = 0, 0
    if s1[i] == s2[j]:
        match = 1 + solve(i-1, j-1)
    else:
        not_match = 0 + solve(i-1, j)
    return match + not_match

def corrected(i, j):
    if i < 0 and j > 0:
        return 0
    if i == 0 and j == 0:
        return 1

    
    match, not_match = 0, 0 
    if s1[i] == s2[j]:   
        match = 1 + solve(i-1, j-1)   # or we can directly return 1 + solve(i-1, j-1)
    else:
        not_match = max(solve(i-1, j), solve(i, j-1))  # directly return max(solve(i-1, j), solve(i, j-1))
    return match + not_match

def memoize(i, j, dp):
    if i < 0 or j < 0:
        return 0
    if i == 0:
        return 1
        
    if dp[i][j] != -1:
        return dp[i][j]

    if s1[i] == s2[j]:
        dp[i][j] = 1 + memoize(i-1, j-1, dp)
    else:
        dp[i][j] = max(memoize(i-1, j, dp), memoize(i, j-1, dp))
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
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[n][m], dp

def print_sequence(cost):
    i, j = len(s1), len(s2)
    s = ""
    while i > 0 and j > 0:
        if s1[i-1] == s2[j-1]:
            s += s1[i-1]
            i -= 1
            j -= 1
        elif cost[i-1][j] > cost[i][j-1]:
            i -= 1
        else:
            j -= 1
    return s[::-1]

s1 = 'bbbab'
s2 = s1[::-1]
print("longest palindromic subseq: ", solve(len(s1)-1, len(s2)-1))
print("longest palindromic subseq: ", corrected(len(s1)-1, len(s2)-1))

# columns should be length smaller(s2) , rows should be length greater (s1)
dp = [[-1]*(len(s2)) for _ in range(len(s1))]
print(dp)
print("memoization: ", memoize(len(s1)-1, len(s2)-1, dp))
ans, cost_matrix = tabulate(len(s1), len(s2))
print("tabulation: ", ans, cost_matrix)
print("sequence: ",print_sequence(cost_matrix))