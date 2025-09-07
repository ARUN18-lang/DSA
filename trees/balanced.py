class TreeNode:
    def __init__(self, val):
        self.left = None
        self.val = val
        self.right = None


# balanced tree = (height(left tree) - height(right tree) <= 1)
def balance(node):
    if node is None: return 0
    
    l = balance(node.left)
    r = balance(node.right)
    #at any moment, the height of left and right tree violates the condition,
    #then it is not a balanced tree, hence we can return -1.
    if l == -1 or r == -1: return -1
    if abs(l-r) > 1: return -1   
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

res = balance(t)
print(res != -1)