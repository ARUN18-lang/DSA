class TreeNode:
    def __init__(self, val):
        self.left = None
        self.val = val
        self.right = None


def maxDepth(node):
    if node is None: return 0
    left = maxDepth(node.left)
    right = maxDepth(node.right)
    return 1 + max(left, right)

t = TreeNode(1)
t.left = TreeNode(2)
t.right = TreeNode(5)
t.left.left = TreeNode(3)
t.left.right = TreeNode(4)
t.right.left = TreeNode(6)
t.right.right = TreeNode(7)
t.left.left.left = TreeNode(10)
t.left.left.left.left = TreeNode(11)

print(maxDepth(t))