numbers = [ 1 , 1 , 2 , 3 , 4]  
first = set(numbers)
second = {1 , 4}
second.add(5)
print(first)
print(first)
len(second)
print(first)

print(first | second) # union
print(first & second) # intersection
print(first - second) # subtraction removes common numbers.
print(first ^ second) # returns the numbers that are either in first or second but not both.
# set is unordered and index cannot be accessed.
#print(first[0]) #throws error

if 1 in first:
    print("yes")