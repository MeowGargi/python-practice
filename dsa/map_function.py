items = [
    ("Product3" , 10),
    ("Product1" , 9),
    ("Product2" , 9),    
]


# x = map(lambda item: item[1] , items)
# for itwm in x:
#     print(itwm)

# prices = list(map(lambda item: item[0], items))
# print(prices)


# items.sort(key=lambda item: item[0])
# print(items)


x = list(filter(lambda item: item[1] >= 10 , items))
print(x)

filtered = map(filter(lambda item : item[0] == "Product1" , items) , items)
print(filtered) # gives the hashcode