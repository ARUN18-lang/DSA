class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = 0

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, num):
        node = self.root

        for i in reversed(range(32)):
            bit = (num >> i) & 1
            if bit not in node.children:
                node.children[bit] = TrieNode()
            node = node.children[bit]
        node.end = 1
    
    def findMaxXor(self, target):
        node = self.root
        ans = []
        for i in reversed(range(32)):
            bit = (num >> i) & 1
            toggle = 1 - bit
            if toggle in node.children:
                node = node.children[toggle]
            else:
                node = node.children[bit]
            ans.append(node.children)
        return ans

    def print_trie(self):
        self._dfs(self.root, "")
    
    def _dfs(self, node, path):
        if node.end:
            print(path)
        
        for b, child in node.children.items():
            self._dfs(child, path+str(b))
        
        

arr = [9, 8, 7, 5, 4]
x = 8
t = Trie()

for num in arr:
    t.insert(num)

t.print_trie()

max_xor = 0

for i in arr:
    max_xor = max(max_xor, len(t.findMaxXor(x)))
print(max_xor)

