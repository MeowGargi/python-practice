# when we do for tupless
# generator objects aare iterable
# they dont store value in memory to remove the size load
# values = { x * 2 for x in range(10000000000000)}
# memory can get full.
from sys import getsizeof

values = (x * 2 for x in range(1000))
print( "gen:", getsizeof(values))
#print(len(values)) this gives an error as no len
values = [x * 2 for x in range(1000)]
print("list:" , getsizeof(values))



