from functools import reduce
numbers = [2,4,6,3,7,5]
result = reduce(lambda x, y: x + y, numbers)
print(result)  # Output: 15