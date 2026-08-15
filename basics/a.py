varible = "hello"
print(type(varible)) #this method infers type
"""this is also a way to write comments in python"""
#python does not support increment operator
var = 10
# if( var > 2 or varible == "hello"):
#     print("yes")
#     print("yes it is")
# else:
#     print("no") 
# var2 = 3
# var2 **= 2
a = 10/3
print( a)
a = round(a , 3)
print(a)

# i actually after \ line continuation symbol tried to add a comment and gave space after \ and python tagged it as error as it was space then + 6 ..

total = 1 + 2 + 3 + 4 + \
6 + 7 + 8
print(total)
# so to solve this u can do is use ()
total = (1 + 2 + 4
+ 6 + 7 + 8)
print(total)
age = 23
if(age > 20):
        print(age)
elif( age == 23):
        print(age)
else:
        print("nothing")
        

print("exlcuding 5")
for x in range(5):
        print(x)
print("from 1 to 5")
for x in range( 1 , 6):
        print(x)
print("from step size 2")        
for x in range( 1, 6 , 2):
        print(x)                

   
