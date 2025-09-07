class RangeMin:
    def __init__(self):
        self._ans = []
    
    def findmin(self, arr, queries):
        for num in range(len(queries)):
            l, r = queries[num][0], queries[num][1]
            mini = min(arr[l:r+1])
            self._ans.append(mini)
        return self._ans
        

def solve(arr, queries, ans):
    for i in range(len(queries)):
        l, r = queries[i][0], queries[i][1]
        mini = min(arr[l:r+1])
        ans.append(mini)
    return ans

arr = [1, 0, 3, 2, 4, 2, 1]
q = [[1, 3], [3, 6], [2, 5]]
ans = []
res = solve(arr, q, ans)
print(res)

R = RangeMin()
print(R.findmin(arr, q))
