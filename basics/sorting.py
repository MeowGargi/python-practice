# numbers = [3 , 51 , 34 , 56 , 7 , 8]
# # numbers.sort() # ascending
# # print(numbers)

# # numbers.sort(reverse=True) # descending
# # print(numbers)

# sorted(numbers) #returns a new sorted list
# print(numbers)


# print(sorted(numbers , reverse=True))
# print(numbers)


#tuple
items = [
   ("Product1" , 10),
   ("Product2" , 9),
   ("Product3" , 12),
]
#function to sort tuple like these 
#items.sort() #this wont work

def sort_item(item):
    return item[0]

items.sort(key=sort_item) #it passes each item 
print(items)