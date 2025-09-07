class TreeNode:
    def __init__(self, val):
        self.left = None
        self.val = val
        self.right = None


def dia(node, maxi):
    if node is None: 
        return 0

    l = dia(node.left, maxi)
    r = dia(node.right, maxi)
    maxi.append(l+r)
    return max(l, r) + 1

t = TreeNode(1)
t.left = TreeNode(2)
t.right = TreeNode(5)
t.left.left = TreeNode(3)
t.left.right = TreeNode(4)
t.right.left = TreeNode(6)
t.right.right = TreeNode(7)
t.left.left.left = TreeNode(8)
t.left.left.left.left = TreeNode(9)

maxi = []
print(dia(t, maxi))
print(max(maxi))



