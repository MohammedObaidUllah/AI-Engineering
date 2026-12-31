# from functools import wraps

# def log(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         print("Starting")
#         result = func(*args, **kwargs)
#         print("Finished")
#         return result

#     return wrapper
# @log
# def multiply(a, b): 
#     return a * b

# print(multiply(4, 5))
# print(multiply.__name__)

# def double_result(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         result = func(*args, **kwargs)
#         return result * 2
#     return wrapper

# @double_result
# @log
# def add(a, b):
#     return a + b
# # add = double_result(log(add(3, 5)))

# print(add(3, 5))    
# print(add(10, 20))
# print(add.__name__)


# def multiply(factor):          # factor = 3
#     def decorator(func):
#         @wraps(func)
#         def wrapper(*args, **kwargs):
#             result = func(*args, **kwargs)
#             return result * factor
#         return wrapper
#     return decorator           # Returns here

# @multiply(3)
# @multiply(2)
# def add(a, b):
#     return a + b

# print(add(3, 5))


# # add = multiply(3)multiply(2)(add)


from functools import wraps

def double_result(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result * 2
    return wrapper


def add_one(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result + 1
    return wrapper


@add_one
@double_result
def add(a, b):
    return a + b

print(add(3, 5))