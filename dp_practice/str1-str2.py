def solve(i, j):
    if i == 0 or j == 0:
        return 0

    if s1[i-1] == s2[j-1]:
        return 1 + solve(i-1, j-1)
    else:
        return max(solve(i-1, j), solve(i, j-1))

def minimumOperationsInsDel(n, m, lcs):
    return abs(n-lcs) + abs(m - lcs)

def minimumOperationsDelReplace(n, lcs):
    return abs(lcs - n)

s1 = 'abcd'
s2 = 'anc'
n, m = len(s1), len(s2)
lcs = solve(n, m)
print('lcs of s1 and s2: ', lcs)

# insertion and deletion
print(f'minumum operations to convert {s1} to {s2}: ', minimumOperationsInsDel(n, m, lcs))

# deletion and replace
print(f'minumum operations to convert {s1} to {s2}: ', minimumOperationsDelReplace(n, lcs))
