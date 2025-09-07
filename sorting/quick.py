def quick_sort(arr, low, high):
    if low < high:
        p = partition(low, high, arr)
        quick_sort(arr, low, p-1)
        quick_sort(arr, p+1, high)

def swap(arr, i, j):
    arr[i], arr[j] = arr[j], arr[i]
    

def partition(low, high, arr):
    pivot = arr[low]
    i, j = low, high
    while True:
        while i <= j and arr[i] <= pivot:
            i = i + 1
        
        while i <= j and arr[j] >= pivot:
            j = j - 1
        
        if i <= j:
            swap(arr, i, j)

        else: break
    # if i and j crosses swap(pivot, arr[j])
    swap(arr, low, j)
    partition_ind = j
    return partition_ind

arr = [4, 6, 2, 5, 7, 9, 1, 3]
low, high = 0, len(arr)-1
quick_sort(arr, low, high)
print(arr)
