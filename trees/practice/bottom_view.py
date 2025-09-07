from collections import deque

class TreeNode:
    def __init__(self, val=0):
        self.val = val
        self.left = None
        self.right = None
        self.ans = {}
    
    def View(self, root):
        def solve(root, h):
            if root is None: 
                return 0
            
            q = deque()
            q.append([root, h])

            while q:
                size = len(q)
                for _ in range(size):
                    node, h = q.popleft()

                    if h not in self.ans:
                        self.ans[h] = []

                    self.ans[h].append(node.val)

                    if node.left:
                        q.append([node.left, h-1])
                    if node.right:
                        q.append([node.right, h+1])

            return self.ans
        
        solve(root, 0)

    def print_tree(self, root, type):
        if type == 'Bottom':
            bottom = self.View(root)
            print('Bottom view of Tree: ', end=" ")
            for k, v in bottom.items():
                print(v[-1], end=" ")
                
        if type == 'top':
            top = self.View(root)
            print('Top view of tree: ', end=" ")
            for k, v in top.items():
                print(v[0], end=" ")
            

    

tree = TreeNode(-10)
tree.left = TreeNode(9)
tree.right = TreeNode(20)
tree.right.left = TreeNode(15)
tree.right.right = TreeNode(7)

tree.print_tree(tree, 'Bottom')                    

                    
    

            
        
