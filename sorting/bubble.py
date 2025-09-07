def solve(arr):
    for i in range(len(arr)-1):
        did_swap = False
        for j in range(0, len(arr)-i-1):
            if arr[j] >= arr[j+1]:
                did_swap = False
                temp = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = temp

        if did_swap == False:  # if array is already sorted , then no need for further pass , best case - o(n)
            break  

    return arr

arr = [13, 46, 24, 52, 20, 9]
print(solve(arr))