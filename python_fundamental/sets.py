#Set: an unordered, mutable collection of unique items, written with {}.

s = {1,2,3,3,4,5,6,5}
print(type(s))
print(s)         # set doesn't allow duplicates
t = (1,2,3,4,5)
print(set(t))  # changes tuple to a set
print(set("Hello"))  # order varies
print(set([1,2,3,4,5,6,4]))  # changes list to a set
print(set())   # prints set(), not{} that's a dict

## membership check
print(5 in s)

## length
print(len(s))

## loop
for i in s:
    print(i)

## adding items
k = {1,2,3,4}
k.add(5)     # would add 5
print(k)
k.add(2)     # no changes since 2 is already present
print(k)
k.update([6,7])   # would upadate the set and add the num
print(k)
k.update({8},(9,0))  # would upadate the set and add the num
print(k)

## removing items:
w = {10,20,30,40,50}
w.discard(10)    # discards the given num
print(w)
w.remove(20)   # removes the given num
print(w)
w.pop()    # removes an arbituary num
print(w)
w.clear()   # clears the set
print(w)

## set operations:
a = {1,2,3,4}
b = {3,4,5,6}

# union: all items
print(a.union(b))

# intersection: items which are common
print(a.intersection(b))

# difference: in 'a' not 'b'
print(a.difference(a))
print(b.difference(a))

# symmetric difference: in one not both
print(a.symmetric_difference(b))

## Subset, superset, disjoint checks:
d = {1,2,3}
f = {1,2,3,4,5}
print(d.issubset(f))    # (d <= f)
print(d.issuperset(f))  # (d >= f)
print(d.isdisjoint({4,5}))   # have them in common
print(d < f)  # proper subset

## set methods:
r = {10,20,30,40,50,60}
print(min(r))  # shows min in the set
print(max(r))  #shows max in the set
print(sum(r))  # tells the sum of set
print(len(r))  # tells len of set
print(sorted(r))
print(r.copy())

## frozenset:
print(frozenset(r))