# variables and data types

name = "dnyanda"
print(type(name))  #str() is used to convert the variable into a string.
print(name)       # when a data type is not assigned to a variable, it's defualt data type is a string.
# anything elnclosed in single os double quotes is a string().
greeting = "hello world"
print(greeting)
greet = 'hello world'
print(greet)


age = int(9)
print(type(age))
print(age)          # int() is used to change the variable into an integer.
# problems
age_num = int(4.567)
print(age_num)
age_num2 = int(50.0)
print(age_num2)


height = float(5.4)
print(type(height))
print(height)       # float() is used to change the variable into a float.
# problems
height_2 = float(5)
print(height_2)


is_student = True
print(type(is_student))
print(is_student)     #bool() has two value True and False.

# useful functions:
x = 10
# tpye() -->  tells you the data type.
print(type(x))
# id() -->  tells you the memory address of the subject.
print(id(x))
# isinstance() -->  True/False check of the type.
print(isinstance(x,str))

## Multiple assignment and swapping:
# same value to all
a = b = c = 0
print(a , b , c)
# different values
x , y = 10 , 20
print(x , y)
# swap
x , y = y , x
print(x , y)


## data-types:

# Category	                                   Types
# Numeric	           -->               int, float, complex 
# Boolean	           -->               bool (True, False)
# Text	               -->                      str
# Sequence	           -->               list, tuple, range
# Set	               -->                set, frozenset
# Mapping	           -->                     dict
# None  	           -->                NoneType (None)


z = 3 + 4j        # complex: numbers with a real and an imaginary part.
print(z.real)
print(z.imag)
print(type(z))

fs = frozenset([1, 2, 3, 3])  # frozenset : it is an immutable version of set.
print(fs)
print(type(fs))


### numeric-types
i = 10                  # int
f = 4.20                # float
sci = 2.5e4             # scientific notation
print(sci)
b = 0b101              # binary literal, bin()
print(b)
print(bin(10))
o = 0o17               # octal, oct()
print(o)
print(oct(10))
h = 0xFF               # hex, hex()
print(h)
print(hex(200))
