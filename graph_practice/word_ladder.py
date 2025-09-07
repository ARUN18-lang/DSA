from collections import deque

def check(word, wordlist):
    neighbors = []
    for i in range(len(word)):
        for j in range(97, 123):
            new_word = word[:i] + chr(j) + word[i+1:]
            if new_word in wordlist and new_word != word:
                neighbors.append(new_word)

    return neighbors

def bfs(st, target, path):
    s = set(words)
    q = deque()
    q.append((st, 1))

    while q:
        word, level = q.popleft()
        path.append(word + "->")
        if word == target:
            return (word, level, path)
        
        for neighbor in check(word, s):
            s.remove(neighbor)
            q.append((neighbor, level+1))  
     

stWord = 'hit'
end = 'cog'
words = ['hot', 'dot', 'dog', 'lot', 'log', 'cog']
path = []
print(bfs(stWord, end, path))
