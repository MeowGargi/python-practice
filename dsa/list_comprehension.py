# items = [
#     ("Products1", 10),
#     ("Products2", 12),
#     ("Products3", 9),
# ]

# prices = [item[1] for item in items]
# print(prices)


# filtered = [item for item in items if item[1] >= 10]
# print(filtered)

# arr = [1 , 2 , 3 ,4 , 5 , 6, 7 , 8]
# odd = [i for i in arr if i % 2 != 0 ]
# print(odd)
# n = [int(x) for x in input("Enter numbers seperated by space: " ).split()]
# def is_prime( num ):
#     if num <= 1:
#         return False
#     for i in range( 2 , num):
#         if num % i == 0:
#             return False
        
#     return True 
   
# filtered = [i for i in n if is_prime(i)]
# print(filtered)


# def is_prime(num):
#     if num <= 1:
#         return False
#     for i in range(2 , int(num**0.5 ) + 1):
#         if num % i == 0:
#             return False
#     return True

# for i in range( 1 , 51):
#     if is_prime(i):
#         print( i , end=" ")


name = input("Enter you name: ")
print(name)

num = int(input("Enter a number: " ))
print(num)

ch = input("Enter a char: ")[0]
print(ch)



