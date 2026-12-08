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

## searching and counting:
h = [1,5,2,4,5,6]
print(h.count(5))    # counts how many times the num is present
print((h.index(5)))  # tells the first position of the number in the list
print(5 in h)

## ordering
w = "strawberry"
w = list(w)
w.sort()   # sorts in alphabetical order
print(w)
w.sort(reverse=True)  # sorts in reverse alphabetical order
print(w)
w.reverse()   # works the same as sort()
print(w)

y = [1,2,3,4,5]
y.sort()   # sorts the list
print(y)
y.sort(reverse=True)   # sorts in reverse order
print(y)
y.reverse()   # works the same as sort()
print(y)

t = [80,50,10,30]
print(sorted(t))  # sorted() makes a new list keeping the orignal unchanged
print(t)

words = ["Strawberry", "Kiwi", "Cherry"]
words.sort(key=len)
print(words)

## built-in-function
v = [1,2,3,4,5]
print(min(v))   # shows the minimum value.
print(max(v))   # shows the maximum value.
print(sum(v))   # shows the sum of the list.
print(len(v))   # shows the length of the list.

##Concatenation, repetition, comparison:
print([1,2] + [3])  # concatination
print(["*"] * 4)   # repetition
print([1,2] == [1,2])  # comparison
print([1,5] > [1,6])   # compared the list, item by item

## copying lists
a = [1,2,3,4]
b = a
b.append(5)
print(b)
print(a)

c = [1,2,3,4]
d = c.copy()
d.append(5)
print(d)
print(c)