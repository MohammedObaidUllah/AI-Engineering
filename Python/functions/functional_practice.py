from functools import reduce
# numbers = [5, 12, 7, 18, 3, 24, 9]
numbers = [1, 2, 3, 4, 5]


result = reduce(
    lambda a, b: a + b, 
    map(
        lambda x: x * x, 
        filter(lambda x: x > 10, numbers)
        ),
        0
    )

print(result)