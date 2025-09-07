def solve(i, j, dp):
    if i < 0:
        return j + 1
    if j < 0:
        return i + 1
    if dp[i][j] != -1:
        return dp[i][j]

    if s1[i-1] == s2[j-1]:
        dp[i][j] = 0 + solve(i-1, j-1, dp)
    else:
        dp[i][j] = min(
            1 + solve(i, j-1, dp),  # insertion
            1 + solve(i-1, j, dp),   # deletion
            1 + solve(i-1, j-1, dp)   # replacing
        )
    return dp[i][j]

def recursion(i, j):
    if i < 0:
        return j + 1
    if j < 0:
        return i + 1

    if s1[i-1] == s2[j-1]:
        return 0 + recursion(i-1, j-1)
    else:
        return min(
            1 + recursion(i, j-1),  # insertion
            1 + recursion(i-1, j),   # deletion
            1 + recursion(i-1, j-1)   # replacing
        )
s1 = 'horse'
s2 = 'ros'
n, m = len(s1), len(s2)
dp = [[-1]*(m+1) for _ in range(n+1)]
print(solve(n, m, dp))
print(recursion(n, m))
