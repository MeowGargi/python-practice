numbers = [ 1 , 2 , 3]
print(*numbers)
print(1,2,3)

values = list(range(5))
values = [*range(5), *"Hello"] #unpacking the string.
print(values)

first = [1 , 2]
second = [3]
values = [*first, "a" , *second, *"Hello"]

first = {"x" : 1}
second = {"x" : 10, "y":2}
combined = {**first, **second, "z": 1}
print(combined)