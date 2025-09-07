class SegmentTree:
    def __init__(self):
        self.segment = [0]*(len(arr)*4)
    
    def build(self, ind, arr, low, high):
        if low == high:
            self.segment[ind] = arr[low]
            return arr[low]

        mid = (low+high)//2
        left = self.build(2*ind+1, arr, low, mid)
        right = self.build(2*ind+2, arr, mid+1, high)
        self.segment[ind] = min(left, right)
        return self.segment[ind]

    def query(self, ind, arr, low, high, l, r):
        # no overlap
        if high < l or r < low:
            return 0
         
        # complete overlap
        if l >= low or high <= r:
            return self.segment[ind]
    
        # partial overlap
        mid = (low+high)//2
        left = self.query(2*ind+1, arr, low, mid, l, r)
        right = self.query(2*ind+2, arr, mid+1, high, l, r)
        return min(left, right)

    def update(self, ind, low, high, target_ind, target_val):
        if low == high:
            self.segment[target_ind] = target_val
            print(f"successfully updated at {target_ind} with {target_val}")
            return 
        
        mid = (low+high)//2
        # go left
        if target_ind <= mid: self.update(2*ind+1, low, mid, target_ind, target_val)
        else: self.update(2*ind+2, mid+1, high, target_ind, target_val)

        self.segment[ind] = min(self.segment[2*ind+1], self.segment[2*ind+2])
        return self.segment[ind]
    

typ, arr = 2, [2, 1, 0, 3, 4, 2, 1]
low, high = 0, len(arr)-1
queries = [(2, 4), (1, 4), (0, 5)]


for l, r in queries:
    if typ == 1:
        st = SegmentTree()
        st.build(0, arr, low, high)
        print(f"segment tree built successfully : {st.segment}")
        print(f"minimum element ({l}-{r}) {st.query(0, arr, low, high, l, r)}")
        
    elif typ == 2:
        st = SegmentTree()
        ind, val = 1, 5
        st.update(0, low, high, ind, val)
        print(st.segment)
        arr[ind] = val
        break

