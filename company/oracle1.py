class Solution:
    def __init__(self):
        self.ans = [-1]*(len(arr))
    
    def FindSubarray(self, arr, k):
        dic = {}
        left = 0
        for right in range(len(arr)):
            if arr[right] not in dic:
                dic[arr[right]] = 1
            else:
                dic[arr[right]] += 1
            
            while len(dic) >= k:
                self.ans[left] = (right-left+1)
                dic[arr[left]] -= 1
                if dic[arr[left]] == 0:
                    del dic[arr[left]]
                left += 1
        
        return self.ans

arr = [1, 2, 2, 3, 1, 2, 1, 3]
k = 3
sol = Solution()
print(sol.FindSubarray(arr, k))