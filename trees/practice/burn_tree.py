from collections import deque
    
class TreeNode:
    def __init__(self, val=0):
        self.val = val
        self.left = None
        self.right = None
    
    def BurnTree(self, src, parent):
        
        q = deque()
        q.append(src)
        parent[src] = -1

        while q:
            size = len(q)

            for _ in range(size):
                node = q.popleft()
                
                if node.left is not None:
                    if node.left not in parent:
                        parent[node.left] = node
                    q.append(node.left)
                
                if node.right is not None:
                    if node.right not in parent:
                        parent[node.right] = node
                    q.append(node.right)

        return parent

    def Calculate_time(self, src, parent, time):
        q = deque()
        q.append([src, time])
        visited = set()
        visited.add(src)

        while q:
            size = len(q)

            for _ in range(size):
                node, time = q.popleft()

                if node.left is not None and node.left not in visited:
                    visited.add(node.left)
                    q.append([node.left, time+1])
                
                if node.right is not None and node.right not in visited:
                    visited.add(node.right)
                    q.append([node.right, time+1])
                
                if parent[node] != -1 and parent[node] not in visited:
                    visited.add(parent[node])
                    q.append([parent[node], time+1])

        return time

tree = TreeNode(-10)
tree.left = TreeNode(9)
tree.right = TreeNode(20)
tree.right.left = TreeNode(15)
tree.right.right = TreeNode(7)

parent = {}
tree.BurnTree(tree, parent)
print(tree.Calculate_time(tree.left, parent, 0))