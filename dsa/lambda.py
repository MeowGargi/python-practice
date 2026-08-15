# one line annonymous function
# clear code using lamda
items = [
    ("Product1", 10),
    ("Product1", 10),
    ("Product1", 10),
]
items.sort(key=lambda item:item[1])
print(items)