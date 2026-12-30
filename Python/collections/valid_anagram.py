# Problem Statement:
# Given two strings s and t, return True if t is an anagram of s, and False otherwise.
# An anagram contains exactly the same characters with the same frequencies, potentially in a different order.

def valid_anagram(s, t):
    if len(s) != len(t):
        return False
    s_freq = {}
    for ch in s:
        s_freq[ch] = s_freq.get(ch, 0) + 1
    for ch in t:
        if ch not in s_freq or s_freq[ch] == 0:
            return False
        s_freq[ch] -= 1
    return True

if __name__ == "__main__":
    s = input("Enter s:").lower().strip()
    t = input("Enter t:").lower().strip()
    print(valid_anagram(s, t))
    