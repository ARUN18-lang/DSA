class TrieNode:
    def __init__(self):
        self.children = {}
        self.endswith = 0
        self.countPrefix = 0
    
    def get_trie(self, word):
        return self.children[word]
    
class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):
        node = self.root

        for letter in word:
            if letter not in node.children:
                node.children[letter] = TrieNode()

            node = node.get_trie(letter)
            node.countPrefix += 1
        node.endswith += 1
    
    def EndsWith(self, word):
        node = self.root
        for letter in word:
            if letter not in node.children:
                return 0
            node = node.children[letter]
        return node.endswith
    
    def StartsWith(self, word):
        node = self.root
        for letter in word:
            if letter not in node.children:
                return 0
            node = node.children[letter]
        return node.countPrefix
    
    def Erase(self, word):
        node = self.root

        for letter in word:
            if letter not in node.children:
                return 0
            node = node.children[letter]
            node.countPrefix -= 1
        node.endswith -= 1
        print(f'Erased {word} successfully')
    
    def print_trie(self):
        self._dfs(self.root, "")
    
    def _dfs(self, node, path):
        if node.endswith:
            print(path)
        
        for letter, child_node in node.children.items():
            self._dfs(child_node, path+letter)

words = ['apple', 'apple', 'apps', 'apps', 'apps']

t = Trie()
for w in words:
    t.insert(w)

t.print_trie()
print(t.EndsWith('apple'))
print(t.StartsWith('apps'))
t.Erase('apps')
print(t.StartsWith('apps'))