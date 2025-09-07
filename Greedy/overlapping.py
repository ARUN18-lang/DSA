def solve(intervals):
    sorted_intervals = sorted([(e, s) for s, e in intervals])
    freetime = sorted_intervals[0][0]
    non_overlap_cnt = 0
    ans = [(sorted_intervals[0][1], sorted_intervals[0][0])]

    for ind, (end, st) in enumerate(sorted_intervals):
        if ind == 0: continue

        if st >= freetime:
            non_overlap_cnt += 1
            ans.append((st, end))
            freetime = end
    
    return ans, non_overlap_cnt

intervals = [(0, 5), (3, 4), (1, 2), (5, 9), (5, 7), (7, 9)]
ans, non_overlap_cnt = solve(intervals)
print(ans)
print(non_overlap_cnt)
