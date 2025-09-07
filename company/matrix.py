def solve(nums, ans, row, col):
    iter = row+col
    for i in range(iter-1):
        temp = []
        r=0 if i < col else i-col+1
        c=i if i < col else col-1

        while r < row and c >= 0:
            temp.append(nums[r][c])
            r += 1
            c -= 1

        if i % 2 == 0:
            ans.extend([temp[::-1]])
        else:
            ans.extend([temp])
    return ans

nums = [[1, 2, 3, 4], 
        [4, 5, 6, 7], 
        [7, 8, 9, 10],
        [11, 12, 13, 14]]

r, c = len(nums), len(nums[0])
ans = []
print(solve(nums, ans, r, c))