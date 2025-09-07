class TreeNode:
    def __init__(self, val):
        self.left = None
        self.val = val
        self.right = None


def iterative(root):
    stack = []
    ans = []
    stack.append(root)
    while stack:
        node = stack.pop()
        if node.left: stack.append(node.right)
        if node.right: stack.append(node.left)
        ans.append(node.val)
    return ans

t = TreeNode(1)
t.left = TreeNode(2)
t.right = TreeNode(5)
t.left.left = TreeNode(3)
t.left.right = TreeNode(4)
t.right.left = TreeNode(6)
t.right.right = TreeNode(7)

print(iterative(t))