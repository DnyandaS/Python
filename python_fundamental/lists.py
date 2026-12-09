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
b = a                # 'b' does not copy 'a', it just gives the same list a new name.
b.append(5)          # that's why changing 'b' also changes 'a'.
print(b)
print(a)
print(id(a) == id(b))     # you can check it using id(). It give 'True' for same objects but 'False' for different objects.

c = [1,2,3,4]
d = c.copy()          # here 'd' copies 'c' so it creates a new list, 'c' and 'd' are different objects.
d.append(5)           # that's why when you make changes only the new list changes.
print(d)               
print(c)
print(id(c) == id(d))   # you can check it using id(). It give 'True' for same objects but 'False' for different objects.


## nested list(2d-lists/matrices):
m = [[1,2,3],
     [4,5,6],
     [7,8,9]]
print(m[1][2])   # m[1] is the 'row' and [2] is the 'column'

# to print the matrix
for row in m:
    for val in row:
        print(val, end = " ")
    print()

# to create a 2d-list
grid = [[0] * 3 for row in range(3)]
print(grid)
grid[0][0] = 5    # grid[row][column] = [value you wanna put in that rown/column]
print(grid)
# grid[2][1] = 5
# print(grid)   # prints '5' in row-2 and column-1.

## list comprehension:
#A list comprehension is a shortcut for building a new list from an old one, in a single line.

doubled = []
for i in range(1,6):
    doubled.append(i ** 2)   # normally how you would double the list
print(doubled)    # prints squares from range 1 to 5.

# shortcut according to list-comprehension.
doubled = [i ** 2 for i in range(1,6)]
print(doubled)      # prints squares from range 1 to 5.

# pattern : [ what_you_want_to_store   for  item  in  some_sequence ]

