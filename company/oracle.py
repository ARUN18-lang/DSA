import heapq

def get_maximum(arr):
    nums = [-i for i in arr]
    heapq.heapify(nums)
    return -heapq.heappop(nums)

def check(root_ind, arr):
    return all(arr[root_ind] <= arr[ind] for ind in range(len(arr)) if ind != root_ind)

def solve(arr, root_maximum):
    root_maximum_index = arr.index(root_maximum)
    while not check(root_maximum_index, arr):
        maximum = get_maximum(arr)
        curr_maximum_index = arr.index(maximum)
        if curr_maximum_index == 0:
            break
        operation1 = maximum - 1
        operation2 = arr[curr_maximum_index-1] + 1
        arr[curr_maximum_index] = operation1
        arr[curr_maximum_index-1] = operation2
    return arr

arr = [5, 15, 19]
root_maximum  = max(arr)
print(solve(arr, root_maximum))
print("maximum: ", max(arr))