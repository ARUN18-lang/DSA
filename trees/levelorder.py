from collections import deque

class TreeNode:
    def __init__(self, val):
        self.left = None
        self.val = val
        self.right = None


def level(root):
    ans = []
    if root is None: return ans
    q = deque()
    q.append(root)
    while len(q) != 0:
        size = len(q)
        temp = []
        for i in range(size):
            node = q.popleft()
            if node.left is not None:
                q.append(node.left)
            if node.right is not None:
                q.append(node.right)
            temp.append(node.val)
        
        ans.append(temp)
    return ans

#1D - array

def bfs(root):
    q = deque([root])
    ans = []

    while q:
        node = q.popleft()
        if node.left: q.append(node.left) 
        if node.right: q.append(node.right)
        ans.append(node.val)
    return ans 




t = TreeNode(-10)
t.left = TreeNode(9)
t.right = TreeNode(20)
t.right.left = TreeNode(15)
t.right.right = TreeNode(7)

print(level(t))
print(bfs(t))