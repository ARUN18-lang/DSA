from collections import deque, defaultdict

class TreeNode:
    def __init__(self, val):
        self.left = None
        self.val = val
        self.right = None


def traverse(node, target, ans):
    if node is None: return False

    ans.append(node.val)

    if node.val == target:
        return True
    
    if traverse(node.left, target, ans) or traverse(node.right, target, ans): #either any one path have target, then we can return the path as answer.
        return ans
    else:
        ans.pop() #backtrack


t = TreeNode(1)
t.left = TreeNode(2)
t.right = TreeNode(5)
t.left.left = TreeNode(3)
t.left.right = TreeNode(4)
t.right.left = TreeNode(6)
t.right.right = TreeNode(7)

target = 7
ans = []
print(traverse(t, target, ans))
