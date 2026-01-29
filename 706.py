import math
from functools import reduce

def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Function is starting...")
        result = func(*args, **kwargs)
        print("Function has ended.")
        return result
    return wrapper

@my_decorator
def add(a, b):
    return a + b


try:
    with open("demo.txt", "w") as f:
        f.write("Hello, this is a demo file!\n")
    with open("demo.txt", "r") as f:
        content = f.read()
    print("File Content:", content)

except FileNotFoundError:
    print(" File not found!")
except Exception as e:
    print(" Some error occurred:", e)

numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x**2, numbers))
print("Squares:", squares)

evens = list(filter(lambda x: x % 2 == 0, numbers))
print("Evens:", evens)
product = reduce(lambda x, y: x * y, numbers)
print("Product:", product)

my_list = ["Kantara", "KGF", "Charlie 777"]
it = iter(my_list)

print("Iterator Output:", next(it))
print("Iterator Output:", next(it))
print("Iterator Output:", next(it))

def simple_generator(n):
    for i in range(1, n+1):
        yield i*i 

print("Generator Output:")
for value in simple_generator(5):
    print(value)

print("Sum:", add(10, 20))


