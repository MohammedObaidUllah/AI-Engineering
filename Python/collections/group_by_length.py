# def group_by_length(words):
#     group = {}
#     for word in words:
#         length = len(word)
#         if length not in group:
#             group[length] = []
#         group[length].append(word)
#     return group

def group_by_length(words):
    group = {}
    for word in words:
        length = len(word)
        group.setdefault(length, []).append(word)
        # word_list = group.setdefault(length, [])
        # word_list.append(word)

    return group

words = ["AI", "code", "bot", "ML", "data"]
result = group_by_length(words)
print(result)