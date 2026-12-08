# List: an ordered, mutable collection that allows duplicates and mixed types, written with [].

num = [10,20,30]
print(num)
mixed = [10,"hey",True,3.2]
print(mixed)
empty = []
print(type(empty))
print(empty)
from_str = list("abc")
print(from_str)
from_range = list(range(1,5))
print(from_range)

## indexing and slicing (same a strings):
x = [10,20,30,40,50,60]
print(x[1])
print(x[0:3])
print(x[0:5:2])

## lists are mutable:
s = [1,2,3,4,5,6]
s[0] = 90
print(s)
s[1:3] = [10,20,30]
print(s)

## traversing:
for i in [1,2,3]:
    print(i)

for i in range(len([1,2,3])):               #len([1, 2, 3]) gives 3 (the list has 3 items).range(3) produces the numbers 0, 1, 2. So i is the position of each item, not the item itself.
    print(i)

for i, x in enumerate(["a", "b"]):
    print(i,x)

## add items
s = [1,2]
s.append(3)
print(s)
s.append([8,9])    # adds list in list. or adds whole list as one item.
print(s)
s.insert(0,5)   # insert(index, value).
print(s)
s.extend([4,7])    # adds at the end of the list.
print(s)

## removing items
r = [10,20,30,40,50,60]
r.remove(60)   # removes given item
print(r)
r.pop()   # removes last item
print(r)
r.pop(0)   # removes index
print(r)
r.clear()
print(r)   # cleares the list

d = [1,2,3,4,5,6]
del d[1:3]  # deletes a slice
print(d)
del d[0]   # deletes by index
print(d)