from collections import deque

def word_ladder(beginWord, endWord, wordList):
    wordSet = set(wordList)
    if endWord not in wordSet:
        return 0
    
    queue = deque([(beginWord, 1)])  # (current_word, steps)

    while queue:
        word, steps = queue.popleft()
        if word == endWord:
            return steps
        
        for i in range(len(word)):
            for ch in 'abcdefghijklmnopqrstuvwxyz':
                next_word = word[:i] + ch + word[i+1:]
                if next_word in wordSet:
                    queue.append((next_word, steps + 1))
                    wordSet.remove(next_word)  # avoid revisiting
    return 0

# 🔹 User Input
beginWord = input("Enter start word: ").lower()
endWord = input("Enter end word: ").lower()
wordList = input("Enter dictionary words separated by space: ").lower().split()

print("Shortest transformation length:", word_ladder(beginWord, endWord, wordList))
