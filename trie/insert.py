class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
    
class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):  
        node = self.root

        for letter in word:
            if letter not in node.children:
                # creates a child , then creates a new trie as reference
                node.children[letter] = TrieNode()
                print(node.children)
            # moves to next reference
            node = node.children[letter]
        node.is_end_of_word = True
    
    def search(self, word):
        node = self.root
        for letter in word:
            if letter in node.children:
                # if found, move to next reference
                node = node.children[letter]
            else:
                return False
        return node.is_end_of_word

    
    def print_trie(self):
        self._dfs(self.root, "")

    def _dfs(self, node, path):
        if node.is_end_of_word:
            print(path)
        
        for letter, child_node in node.children.items():
            self._dfs(child_node, path+letter)


words = ['apple', 'apps', 'bat', 'ball']
t = Trie()
for w in words:
    t.insert(w)

t.print_trie()
print(t.search('apple'))

