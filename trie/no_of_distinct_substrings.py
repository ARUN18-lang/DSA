class TrieNode:
    def __init__(self):
        self.children = {}
    

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):
        node = self.root
        cnt = 1
        for letter in word:
            if letter not in node.children:
                node.children[letter] = TrieNode()
            node = node.children[letter]
            cnt += 1
        return cnt

word = 'ababa'
t = Trie()
substrings = 0
for i in range(len(word)):
    length = t.insert(word[i])
    substrings += length
print(substrings)


        