def solve(arr):
    for i in range(len(arr)):
        j = i
        while j > 0 and arr[j-1] >= arr[j]:
            temp = arr[j]
            arr[j] = arr[j-1]
            arr[j-1] = temp
            j -= 1
    return arr

arr = [13, 46, 24, 52, 20, 9]
print(solve(arr))