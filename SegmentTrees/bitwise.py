import math 

def build(ind, low, high, segment, orr):
    if low == high:
        segment[ind] = arr[low]
        return segment[ind]
    
    mid = (low+high)//2
    left = build(2*ind+1, low, mid, segment, not orr)
    right = build(2*ind+2, mid+1, high, segment, not orr)
    if orr: segment[ind] = left | right
    else: segment[ind] = left ^ right
    return segment[ind]

def update(ind, low, high, target_ind, target_val, orr, segment):
    if low == high:
        segment[ind] = target_val
        return
    
    mid = (low+high)//2
    if target_ind <= mid: update(2*ind+1, low, mid, target_ind, target_val, not orr, segment)
    else: update(2*ind+2, mid+1, high, target_ind, target_val, not orr, segment)
    
    if orr: segment[ind] = segment[2*ind+1] | segment[2*ind+2]
    else: segment[ind] = segment[2*ind+1] ^ segment[2*ind+2]

arr = [1, 6, 3, 5]
n = len(arr)

segment = [0]*(len(arr)*4)
k = int(math.log2(n))
root_op = 0 if n % 2 == 0 else 1

# start with XOR
if n%2 == 0:
    build(0, 0, len(arr)-1, segment, root_op)

# start with OR
else:
    build(0, 0, len(arr)-1, segment, root_op)

print(segment[0])

queries = [(2, 3), (1, 4)]

for ind, val in queries:
    update(0, 0, len(arr)-1, ind, val, root_op, segment)
    print(segment)

# output : 1
# explanation : 1 or 6 = x , 3 or 5 = y , x ^ y = ans....
