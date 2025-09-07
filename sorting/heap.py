import heapq

def heap_sort(arr):
    ans = []
    heapq.heapify(arr)

    for _ in range(len(arr)):
        mini = heapq.heappop(arr)
        ans.append(mini)
    return ans

def max_heap(arr):
    ans = []
    new_arr = [-i for i in arr]

    for _ in range(len(new_arr)):
        mini = heapq.heappop(new_arr)
        ans.append(-mini)
    return ans

arr = [10, 8, 12, 20, 35, -1]
print(arr)
print(heap_sort(arr))
arr1 = [10, 8, 12, 20, 35, -1]
print(max_heap(arr1))