class TreeNode:
    def __init__(self, val):
        self.left = None
        self.val = val
        self.right = None


def iterative(root):
    stack = []
    ans = []
    while True:
        if root is not None:
            stack.append(root)
            root = root.left

        else:
            if len(stack) == 0: break
            node = stack.pop()
            ans.append(node.val)
            root = node.right
    return ans



t = TreeNode(1)
t.left = TreeNode(2)
t.right = TreeNode(5)
t.left.left = TreeNode(3)
t.left.right = TreeNode(4)
t.right.left = TreeNode(6)
t.right.right = TreeNode(7)

print(iterative(t))