from collections import Counter

text = input("Enter text: ")
words = text.lower().split()
freq = Counter(words)
print("Word frequencies:", dict(freq))
