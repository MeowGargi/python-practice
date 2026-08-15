import math
PI = 3.14
print(round(PI))
print(abs(PI))
print(math.floor(PI))
print (math.ceil(PI))
#python 3 
for char in "python":
    print(char)
print("next line")
for x in ['a' , 'b' , 'c']:
    print(x + "\n")

for x in range(5):
    print(x)
print([1,2,3,4])



names = ["John" , "Mary"]
for name in names:
    if name.startswith("J"):
        print("Found")
        break
    else: print("Not found")

""" THIS IS A WHILE LOOP PRACTICE"""
guess = 0
answer = 5
while answer != guess:
    guess = int(input("Guess:" ))

