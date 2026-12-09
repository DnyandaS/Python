## what is a tuple?
# --> tuple is collection of elements that can store multiple values, and different data types. It is ordered(maintains its position) and immutable(cannot change after creation).

# creatinng a tuple
student = ("raj", 18, "cse", 5.0)
print(student)

## tuple method:
num = (6,2,6,4,5,6,2)
print(num.count(6))   # counts how many times '6' appeared in the tuple
print(num.count(2))   # counts how many times '2' appeared in the tuple

print(num.index(2))   # index() tells position of the num

print(min(num))    # tells min num in the tuple
print(max(num))    # tells max num in the tuple
print(sum(num))    # tells sum of num
print(sorted(num))  # sorts into a list

# tuples using indexing
fruits = ("mango", "apple", "cherry", "strawberry", "kiwi")
print(fruits[0])
print(fruits[1])
print(fruits[2])
print(fruits[3])
print(fruits[4])

# tuples slicing
subjects = ("maths",10,"python",4.5)
print(subjects[1:4:2])
print(subjects[1:4])
print(subjects[:4])

# tuples are immutable
numbers = (60, 20, 30, 40, 50)
# numbers[1] = 10
# print(numbers)    # here you would get an type error cause tuple are immutable(meaning they cannot change after creation).

# converting string to tuple
colour = "blue"
print(tuple(colour))

#converting list to tuple
number_list = [1, 2, 3, 4, 5]
print(tuple(number_list))

# converting sequence to tuple
sequence = range(5)
sequence_a = range(1,6)
print(tuple(sequence))
print(tuple(sequence_a))


# tuples membership check

## in 
number = (1,2,3,4,5,6,7,8,9,0)
check = 5 in number
print(check)
print(18 in number)

## not in
re_check = 15 not in number
print(re_check)
print(2 not in number)

# list membership check
num = [10,20,30,40,50]
print(10 in num)
print(10 not in num)

# string membership check
word = "apple"
print("le" in word)
print("ap" not in word)

# tuple packing
# brackets are optional while creating a tuple
number = 1,2,3,4,5
print(number)
print(type(number))

# example
a = 1,
print(type(a))
print(a)

a, = 1,
print(type(a,))
print(a,)

# tuples unpacking
color = ("red","blue", "pink")
c_1, c_2, c_3 = color
print(c_1)
print(c_2)
print(c_3)

# unpacking errors
# c_1, c_2 = color
# print(c_1)
# print(c_2)   # this will give you a value error, because we tried to unpack 3 values into 2 variables.

# c_1, c_2, c_3, c_4 = color
# print(c_1)
# print(c_2)
# print(c_3)
# print(c_4)   # this will give you a value error, because we gave too many values with fewer elements.


## & Sequence
n = None
print(n)
print(type(n))

# Functions without return
def increment(a):
    a += 1

a = 55
result = increment(a)
print(result)


def increment(a):
    a += 1
    return None

a = 5
result = increment(a)
print(result)


result = print("Hi")
print(result)

## '*' - unpacking:
num = [10,20,30,40,50]
a,*mid,b = num
print(a)
print(mid)  # creates a list
print(b)

start , *rest = num
print(start)
print(rest)

## '**kwargs' - unpacking:
def args_a(start, *args, **kwargs):   # args is a tuple
    print(start)
    print(args)
    print(kwargs)   # creates a dict

args_a(1,2,3,4,5,6)

args_b = {"apple":20, "banana":30}
args_a(1,2,3, **args_b)
