def solve(arr):
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            if arr[j] <= arr[i]:
                temp = arr[i]
                arr[i] = arr[j]
                arr[j] = temp
    return arr


def solve1(arr):
    for i in range(len(arr)-1):
        min_ind = i
        for j in range(i+1, len(arr)):
            if arr[j] <= arr[min_ind]:
                min_ind = j
            
        temp = arr[i]  # swap
        arr[i] = arr[min_ind]
        arr[min_ind] = temp
    
    return arr

arr = [13, 46, 24, 52, 20, 9]
print(solve(arr))
arr1 = [13, 46, 24, 52, 20, 9]
print(solve1(arr1))