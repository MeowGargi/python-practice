#tuple is only read only
# u cannot add or remove or modify the list.
#They are immutable
point = 1 , 2
print(type(point))
print(point[0:1])

poin = ()
print(type(poin))



####

p = (1,2)*3
print(p)  #prints (1,2,1,2,1,2)


tex = tuple("Hello World")
print(tex)

x,y,z = point
if 10 in point:
    print(point)