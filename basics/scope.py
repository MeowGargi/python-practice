#scope rule in python is different. You can access any vairable defined in if or for or while loops 
#that means defined in any scope. but not outside the method scope. 
def greet():
    if True:
        message = "a"
    print (message)

nums = { 1 ,2 ,3 ,4}
for n in nums :
    print(n)
print(n)



print(n)
# python does not have block level scope   
# modifying global varibales inside the function
msg = "a"
def check():
    global msg # after using this keyword global it now print B and not a
    msg = "B" # python interpreter will create a local variable in memory even tho it has global varibale msg
    print(msg) # prints B inside the method scope but then outside it, it willl not know if it is changed and carry with global defined value.


check()
print(msg)   # prints a


# avoid using global statements.. and if used try not to modify it inside method
# this is bad practice