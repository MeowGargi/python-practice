point = {"x" : 1, "y" : 2}
list()
tuple()
set()
point = dict(x=1 , y=2)
if "a" in point:
    print(point["a"])
print(point["x"])
print(point.get("a" , 0)) # 0 -> a  default Value

# del point["x"]
print(point)

for key in point:
    print(key , point[key]) #OR

for x in point.items():
    print(x)

for key , value in point.items():
    print(key , value)

# values = []
# for x in range(5):
#     values.append(x*2)
# # [expression for item in items]

# values = [x * 2 for x in range(5)]


values = {}
for x in range(5):
    values[x] = x * 2


values = {x : x * 2 for x in range(5)}
print(values)
 