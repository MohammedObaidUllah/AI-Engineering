def even_numbers(n):
    for i in range(2, n + 1, 2):
            yield i
        
result = even_numbers(10)
print(next(result))
print(next(result))
print(list(result))