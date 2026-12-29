words = ["AI", "Python", "ai"]
freq = {}
for word in words:
    word = word.lower()
    freq[word] = freq.get(word, 0) + 1
print(freq)