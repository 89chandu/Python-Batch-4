# map() , filter() , reduce()

# Map() :
# list ke har element par operation perform karna

# numbers = [1,2,3,4,5]

# result = []

# for num in numbers:
#     result.append(num + 2)

# print(result)  


# def square(num):
#     return num * num

# def multiply(num):
#     return num * 2

# numbers = [1,2,3,4,5]

# result = map(square,numbers)

# print(list(result))


# filter :
# Condition ke basis par element select krta hai

# numbers = [1,2,3,4,5,6,8,10,9,5,3,88,77,100]

# def is_even(num):
#     return num % 2 == 0

# result = filter(is_even,numbers)
# print(list(result))



# Reduce :

# multiple elements ko combine krke ek single value dega
# reduce()

from functools import reduce

def add(a,b):
    return a + b

numbers = [1,2,3,4,5]

result = reduce(add,numbers)
print(result)







