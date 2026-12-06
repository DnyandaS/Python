# input, output, seprators and end parameters.

name = input("Enter your name: ")
print(name)

# using an int() data type.
age = int(input("Enter oyur age: "))
print(age)

# using a float() data type.
height = float(input("Enter your height: "))
print(height)

# using "+" and "," for ouput.
name_1 = "Hello"
name_2 = "World"
print(name_1,name_2)
print(name_1 + name_2)   # both the outcomes will be same.
print(age,height) # this will give two seprate outputs in the same line, but if you use "+" they will be added.
print(age + height)

## using sep/seprator.
#this is used to edd anything in between the ouputs.
print(name_1, name_2, sep = " ")  # this will add spaces in between.
print(name_1, name_2, sep ="~" )  # this will add negation in between.

## using end parameter.
# it is used to add anything at the end of the output.
print(name_1, name_2, end = "~")   # this will add negation at the end.


## escape sequence:
# Code	                   Meaning
# \n	     -->           new line
# \t	     -->            tab
# \\	     -->          backslash
# \' \"	 -->           quotes
# \b	     -->         backspace
# \r	     -->       carriage return

print("Hello\nWorld")
print("Hello\tWorld")
print("Hello\\World")
print("Hello\'World")
print("Hello\"World")
print("Hello\bWorld")
print("Hello\rWorld")

## string formating:
# .format()
name , marks = "Rohan" , 89.536
age = 18
print("Name: %s, Marks: %2.f" % (name , marks))
print("My name is {} and I'm {} years old." .format(name,age))
print("{1} is {0} years old." .format(age , name))       # positional index
print("{n} is {a} years old." .format(n=name , a=age))   # named
#f-string
print(f"{name} got {marks:.1f} marks in python.")
print(f"{name} is going to be {age +1} years old next year.")
# % formating
print("My name is %s and I am %d years old." % (name, age))