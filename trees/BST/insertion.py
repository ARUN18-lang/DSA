class TreeNode:
    def __init__(self, val):
        self.left = None
        self.val = val
        self.right = None


def solve(node, key):
    curr = node
    if curr is None: return TreeNode(key)
    if curr.val > key:
        if curr.left is None:
            curr.left = TreeNode(key)
        else:
            solve(node.left, key)
    else:
        if curr.right is None:
            curr.right = TreeNode(key)
        else:
            solve(node.right, key)

    return node


t = TreeNode(15)
t.left = TreeNode(3)
t.right = TreeNode(17)
t.left.left = TreeNode(2)
t.left.right = TreeNode(6)
t.right.left = TreeNode(11)
t.right.right = TreeNode(19)


solve(t, 1)
solve(t, 0)

def inorder(node):
    if node is None: return

    inorder(node.left)
    print(node.val, end=" ")
    inorder(node.right)

inorder(t)