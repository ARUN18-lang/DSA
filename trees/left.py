from collections import deque, defaultdict

class TreeNode:
    def __init__(self, val):
        self.left = None
        self.val = val
        self.right = None


def traverse(node):
    if node is None: return 0
    q = deque([node])
    ans = []
    while q:
        temp = []
        size = len(q)
        for i in range(size):
            n = q.popleft()
            if n.left:
                q.append(n.left)
            if n.right:
                q.append(n.right)
            temp.append(n.val)
        ans.append(temp[0])

    return ans

# Recursive 

def f(node, level, ans):
    if node is None: return

    if level == len(ans):
        ans.append(node.val)

    f(node.left, level+1, ans)
    f(node.right, level+1, ans)
    return ans


t = TreeNode(-10)
t.left = TreeNode(9)
t.right = TreeNode(20)
t.right.left = TreeNode(15)
t.right.right = TreeNode(7)


print(f(t, 0, []))
print(traverse(t))