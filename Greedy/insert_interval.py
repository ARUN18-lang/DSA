def solve(intervals, new):
    check_end = new[1]
    ans = []
    i = 0
    while i < len(intervals) and intervals[i][1] < new[0]:
        ans.append((intervals[i][0], intervals[i][1]))
        i += 1

    while i < len(intervals) and intervals[i][0] < new[1]:
         pass


intervals = [[1, 2], [3, 4], [5, 7], [8, 10], [12, 16]]
new = [6, 8]
print(solve(intervals, new))