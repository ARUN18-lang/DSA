class TreeNode:
    def __init__(self, val):
        self.left = None
        self.val = val
        self.right = None


def maxPathSum(node, maxi, dp):
    if node is None: return 0

    l = maxPathSum(node.left, maxi, dp)
    r = maxPathSum(node.right, maxi, dp)
    total = node.val + max(l, r)
    dp[node.val] = total
    maxi.append(total)
    return total


t = TreeNode(-10)
t.left = TreeNode(9)
t.right = TreeNode(20)
t.right.left = TreeNode(15)
t.right.right = TreeNode(7)


maxi, dp = [], {}
maxPathSum(t, maxi, dp)
print(max(maxi))
print(dp)
