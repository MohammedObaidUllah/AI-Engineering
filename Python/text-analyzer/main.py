import string
def normalize_text(text):
    cleaned = []
    for char in text:
        if char in string.punctuation:
            cleaned.append(" ")
            continue
        cleaned.append(char)

    return "".join(cleaned).lower().split()

def count_words(words):
    return len(words)

def count_unique_words(words):
    return len(set(words))

def word_frequencies(words):
    word_freq = {}
    for word in words:
        word_freq[word] = word_freq.get(word, 0) + 1

    return word_freq

def most_frequent_word(word_freq):
    if not word_freq:
        return ""
    max_word = max(word_freq, key=word_freq.get)
    return max_word
    
def average_word_length(words):
    if not words:
        return 0
    total_length = sum(len(word) for word in words)
    average_length = total_length / len(words)
    return average_length

def group_by_length(words):
    group = {}
    for word in words:
        length = len(word)
        group.setdefault(length, []).append(word)
    return group

def main():
    while True:
        text = input("Enter a paragraph: ").strip()
        if not text:
            print("Text cannot be empty")
            continue
        words = normalize_text(text)
        if not words:
            print("Text cannot be 'only' punctuations.")
            continue
        break
    word_count = count_words(words)
    uni_word_count = count_unique_words(words)
    word_freq = word_frequencies(words)
    most_freq_word = most_frequent_word(word_freq)
    avg_word_length = average_word_length(words)
    length_group = group_by_length(words)
    print(f"Word Count: {word_count}")
    print(f"Unique Word Count: {uni_word_count}")
    print(f"Word Frequencies: {word_freq}")
    print(f"Most Frequent Word: {most_freq_word}")
    print(f"Average Word Length: {avg_word_length:.2f}")
    print(f"Group By Length: {length_group}")

if __name__ == "__main__":
    main()