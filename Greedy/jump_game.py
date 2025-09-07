# given array, where arr[i] represents the maximum jump you can do, return True if you can reach end of an array else false.
# for each we can jump maximum as possible and track the maxIndex we can jump.  
def solve(jumps):
    maxInd = 0

    for i in range(len(jumps)):
        maxInd = max(maxInd, i+jumps[i])
        if maxInd == i:
            return False
    return True

jumps = [1, 2, 3, 1, 1, 0, 2, 5]
print(solve(jumps))