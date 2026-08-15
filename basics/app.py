# unpacking numberss
numbers = [1 , 2 , 3]
first, second , *other= numbers
first , *other , last = numbers
print(first)
print(other)


def multiply(*numbers):
    multiply(1 , 2 , 3 , 4)