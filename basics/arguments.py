#this * symbol helps in printing a tuple of arguments 
def  multiply(*list):
    print(list)


multiply(2,3,4,5)


def multiply(*list):
    total = 1
    for number in list:
        total *= number
    return total   


print("total :")

print( multiply(2 , 3, 4 ,5))




#this used for passing keyword or key value pairs can be done thru this returns key value pairs as dictionary.
def save_user(**user):
    print(user)


save_user(id=1, name="admin")



def greet():
    if True:
        message ="a"
    print(message)
    if True:
        print(message) 


greet()

