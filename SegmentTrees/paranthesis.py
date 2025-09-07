class Node:
    def __init__(self, open_=0, close_=0, full=0):
        self.open = open_
        self.close = close_
        self.full = full
    
class SegmentTree:
    def __init__(self, brackets):
        self.n = len(brackets)
        self.tree = [Node() for _ in range(4 * self.n)]
        self.build(0, 0, self.n-1, brackets)

    def build(self, ind, low, high, brackets):
        if low == high:
            if brackets[low] == "(":
                self.tree[ind].open = 1
            elif brackets[low] == ")":
                self.tree[ind].close = 1
            return
        
        mid = (low+high)//2
        self.build(2*ind+1, low, mid, brackets)
        self.build(2*ind+2, mid+1, high, brackets)
        left = self.tree[2*ind+1]
        right = self.tree[2*ind+2]

        self.tree[ind] = self.merge(left, right)

    def merge(self, left, right):
        return Node(
            open_ = left.open + right.open - min(left.open, right.close),
            close_ = left.close + right.close - min(left.open, right.close),
            full = left.full + right.full + min(left.open, right.close)
        )
    
    def query(self, ind, low, high, l, r):
        # no overlap
        if high < l or r < low:
            return Node()

        # complete overlap
        if l >= low and high <= r:
            return self.tree[ind]

        # partial overlap
        mid = (low+high)//2
        left = self.query(2*ind+1, low, mid, l, r)
        right = self.query(2*ind+2, mid+1, high, l, r)
        return self.merge(left, right)
    
    def get_tree(self):
        return [(node.open, node.close, node.full) for node in self.tree]
    
brackets = '())(())(())('
st = SegmentTree(brackets)
print(st.get_tree())
queries = [(1, 1), (2, 3), (8, 12)]

for l, r in queries:
    res = st.query(0, 0, len(brackets)-1, l-1, r-1)
    print(f"balanced brackets from ({l}-{r}) : {res.full}")