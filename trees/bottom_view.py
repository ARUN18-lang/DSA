from collections import deque, defaultdict

class TreeNode:
    def __init__(self, val):
        self.left = None
        self.val = val
        self.right = None


def traverse(node, h, hor):
    if node is None: return 0
    d = defaultdict(list)
    q = deque()
    q.append([node, 0])
    ans = []
    mini_h, maxi_h = 0, 0
    while q:
        temp = []
        size = len(q)
        for i in range(size):
            n, h = q.popleft()
            hor.append(h)
            d[h].append(n.val)
            mini_h = min(mini_h, h)
            maxi_h = max(maxi_h, h)
            if n.left:
                q.append([n.left, h-1])
            if n.right:
                q.append([n.right, h+1])
            temp.append(n.val)
        ans.append(temp)
    return ans, mini_h, maxi_h, d


t = TreeNode(-10)
t.left = TreeNode(9)
t.right = TreeNode(20)
t.right.left = TreeNode(15)
t.right.right = TreeNode(7)


h, l, hor = 0, 0, []
res, min_h, maxi_h, d = traverse(t, h, hor)
print(res, min_h, maxi_h, d)
print(hor)

ans = []
for i in range(min_h, maxi_h+1):
    if len(d[i]) > 1:
        ans.append(d[i][1])
    else:
        ans.append(d[i][0])

print(ans)