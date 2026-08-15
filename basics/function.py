from typing import Tuple
def increment( number: int , by: int=1) -> tuple:
    if not isinstance(number , int):
        raise TypeError("number must be int")
    return (number , number + by)




# python sees * as to convert the argument into tuple
def inc( number : int , by : int = 1) -> Tuple[int , int]:
    return (number, number + by)


# for type checking :
def inc( number : int , by : int = 1):
    if not isinstance( number, int):
        raise TypeError("number must be int")
    return (number , number + by)


print(inc(2))



def add( a : int , b : int) -> int:
    return a + b


