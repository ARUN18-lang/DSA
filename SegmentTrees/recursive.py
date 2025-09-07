def solve(ind, low, high, arr, segment):
    if low == high:
        segment[ind] = arr[low]
        return arr[low]
    
    mid = (low+high)>>1
    left = solve(2*ind+1, low, mid, arr, segment)
    right = solve(2*ind+2, mid+1, high, arr, segment)
    segment[ind] = min(left, right)
    return segment[ind]

def query(ind, low, high, l, r):
    # no overlap
    if high < l or r < low:
        return 0
    
    # complete overlap
    if l >= low or high <= r:
        return segment[ind]
    
    # partial overlap
    mid = (low+high)>>1
    left = query(2*ind+1, low, mid, l, r)
    right = query(2*ind+2, mid+1, high, l, r)
    return min(left, right)

def update(ind, low, high, target_ind, target_val, segment):
    if low == high:
        segment[ind] = target_val
        print(f"updated successfully at {target_ind} with {target_val}")
        return
    mid = (low+high)>>1
    # go left
    if target_ind <= mid: update(2*ind+1, low, mid, target_ind, target_val, segment)
    # go right
    else: update(2*ind+2, mid+1, high, target_ind, target_val, segment)
    segment[ind] = min(segment[2*ind+1], segment[2*ind+2])
    return segment[ind]
    
arr = [2, 1, 0, 4, 3, 7]
low, high, segment = 0, len(arr)-1, [0]*(len(arr)*4)
solve(0, low, high, arr, segment)
print(segment)


queries = [(2, 4), (1, 4), (0, 5)]
for l, r in queries:
    print(f"minimum element ({l}-{r}) {query(0, low, high, l, r)}")

# point update 
update(0, low, high, 2, 4, segment)
arr[2] = 4
print(segment)