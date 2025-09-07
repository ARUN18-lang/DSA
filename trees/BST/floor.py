class TreeNode:
    def __init__(self, val):
        self.left = None
        self.val = val
        self.right = None


def solve(node, key, ans):
    if node is None: return None
    
    ceil = abs(node.val-key)
    print(ceil, end=" ")
    
    ans.append([ceil, node.val])

    #print(node.val)
    if node.val > key:
        solve(node.left, key, ans)
    else:
        solve(node.right, key, ans)
    
    return ans



t = TreeNode(15)
t.left = TreeNode(3)
t.right = TreeNode(17)
t.left.left = TreeNode(2)
t.left.right = TreeNode(6)
t.right.left = TreeNode(11)
t.right.right = TreeNode(19)


ans, key = [], 4
res = solve(t, key, ans)
print(res)

maxi, node = float('-inf'), 0
for i in range(len(res)):
    if res[i][0] >= maxi and res[i][1] < key:
        mini = res[i][0]
        node = res[i][1]
print(node)
