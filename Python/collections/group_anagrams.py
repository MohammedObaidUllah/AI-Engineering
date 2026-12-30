import string
def group_anagrams(words):
    group = {}
    for word in words:
        alphabets = dict.fromkeys(string.ascii_lowercase, 0)
        for ch in word:
            alphabets[ch] += 1
        pattern_tuple = tuple(alphabets.values())
        group.setdefault(pattern_tuple, []).append(word)

    return list(group.values())

words = [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
print(group_anagrams(words))