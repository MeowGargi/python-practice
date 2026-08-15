# try:
#     age = int(input("Age: "))
# except ValueError as error:
#     print("You didnt enter a valid age.")
#     print(error)
#     print(type(error))
# except ZeroDivisionError:
#     print("Age cannot be zero. " )
# else:
#     print("No exceptions were thrown.")
# print("Execution continues.")
try:
    age = int(input("Age: "))
    xfactor = 10 / age
except (ValueError , ZeroDivisionError) as error:
    print("You didnt enter a valid age.")
    print(error)
    print(type(error))
else:
    print("No exceptions were thrown.")
print("Execution continues.")