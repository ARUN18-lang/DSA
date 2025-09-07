def solve(st, end):
    meetings = sorted([(j, i, ind+1) for ind, (i, j) in enumerate(zip(st, end))])
    positions = [meetings[0][2]]
    meeting_cnt = 1
    freetime = meetings[0][0]
    for i, (e, s, p) in enumerate(meetings):
        if i == 0: continue
        if s >= freetime:
            freetime = e
            positions.append(p)
            meeting_cnt += 1

    return meetings, positions, meeting_cnt

st = [0, 3, 1, 5, 5, 8]
end = [5, 4, 2, 9, 7, 9]
meetings, positions, no_of_meetings = solve(st, end)
print(meetings)
print(positions)
print(no_of_meetings)