#Dictionary: a collection of key-value pairs, written with {key: value}. It is mutable, keys are unique, and it keeps insertion order
student = {"name" : "jane", "surname" : "austen", "age" : 20}

print(student)
empty = {}
print(empty)

## ways of writing dict
dict_1 = (dict(name="jane",age=20))
print(dict_1)
dict_2 = ([("a",1),("b",2)])
print(dict_2)
dict_3 = dict.fromkeys(["x","y"],0)
print(dict_3)

## accessing values:
print(student["name"])  
print(student.get("city"))   # would get none
print(student.get("city", "N/A"))  # would get "N/A" instead of 'None'

## adding and updating:
student["occupation"] = "writer"   # adds a new key
print(student)
student["name"] = "Jane"   # upadates the existing key, from 'jane' to 'Jane'.
print(student)
student.update({"country":"England" , "age" : 22})  # can add/update, many at once
print(student)

## removing items:
d = {"a":1 , "b":2, "c":3, "d":4,"e":5}
d.pop("a")   # removes the key and returns it's value
print(d)
d.pop("x" , None)  
print(d)
d.popitem()   # removes and returns the last inserted key
print(d)
del d["b"]   # deletes by key
print(d)
d.clear()   # empties the dict
print(d)


## other methods:
print(student.keys())   # returns keys from the dict.
print(student.items())  # returns keys/values from the dict
print(student.values()) # returns values from the dict
student.setdefault("c",3)  # adds "c" only if 'c' is missing
print(student)
e = student.copy()  # shallow copy
print(e)
print(len(student))   # numbers of pairs

## looping
d = {"a":1, "b":2, "c":3, "d":4}
for i in d:    # prints the keys
    print(i)

for i in d.values():   # prints the values
    print(i) 

for i in d.items():  # prints both, keys/values
    print(i)

# cannot add or delete keys while looping itm raises a runtime error.

## membership check:
print("a" in d)  # checks only keys not values
print(1 in d)
print(1 in d.values())  # now it checks in values

## nested dictionaries:
colour = {"c1":{"purple":20 , "blue":50},
          "c2":{"purple":80,"blue":70}}
print(colour["c1"]["purple"])
colour["c2"]["maroon"] = 10
print(colour)
for col,shade in colour.items():
    print(col,shade["purple"],shade["blue"])

## dictionary comprehension:
squares = {x: x**2 for x in range(1,6)}
print(squares) # prints numbers and their squares for range 1 to 5
