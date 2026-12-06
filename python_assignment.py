### topics: Python Basics and Operators, Conditional Statements, Loops and Nested Loops, Lists, Tuples, Sets, Dictionaries, Functions.

## SECTION A – PYTHON HANDS-ON PROBLEM SOLVING
## Part 1 – Basic Mathematical & Logical Problems

# Q.1 : Write a Python program that accepts two numbers from the user and performs the following operations:
# Addition, Subtraction, Multiplication, Division, Modulus
# Display the result of each operation.

# Ans: 
num1 = float(input("Enter num 1: "))
num2 = float(input("Enter num 2: "))
addition = num1 + num2
print("Addition: ",addition)
subtraction = num1 - num2
print("Subtraction: ",subtraction)
multiplication = num1 * num2
print("Multiplication: ",multiplication)
division = num1 / num2 
print("Division: ",division)
modulus = num1 % num2
print("Modulus: ",modulus)

# Q.2 : Write a Python program that accepts the length and breadth of a rectangle from the user and calculates:
# Area of the rectangle, Perimeter of the rectangle
# Display both results.

# Ans : 
length = float(input("Enter length of a rectangle: "))
breadth = float(input("Enter breadth of a rectangle: "))
area = length * breadth
print("Area: ",area)
perimeter = 2 * (length + breadth)
print("Perimeter: ",perimeter)

# Q.3 : Write a Python program to calculate Simple Interest using the following formula:
# Formula: Simple Interest = (Principal × Rate × Time) / 100
# Accept the principal amount, rate of interest, and time from the user and display the calculated simple interest and total amount.

# Ans: 
principle_amount = float(input("Enter principle amount: "))
rate = float(input("Enter rate: "))
time = float(input("Enter time: "))
simple_interest = (principle_amount * rate * time) / 100
print("Simple Interest: ",simple_interest)
total_amount = principle_amount + simple_interest
print("Total Amount: ",total_amount)

# Q.4 : Write a Python program that accepts marks of five subjects from the user and:
# Calculates the total marks, Calculates the percentage, Displays the grade based on the following conditions:
# 90% and above – Grade A
# 75% to below 90% – Grade B
# 60% to below 75% – Grade C
# 40% to below 60% – Grade D
# Below 40% – Fail

# Ans: 
python = int(input("Enter python marks out of 100: "))
maths = int(input("Enter maths marks out of 100: "))
english = int(input("Enter english marks out of 100: "))
gen_ai = int(input("Enter gen_ai marks out of 100: "))
aptitude = int(input("Enter aptitude marks out of 100: "))
total_marks = python + maths + english + gen_ai + aptitude
print("Total marks: ",total_marks)
percentage = (total_marks / 5)
print("Percentage: ",percentage,"%")
if percentage >= 90:
    print("Grade A")
elif percentage >= 75:
    print("Grade B")
elif percentage >= 60:
    print("Grade C")
elif percentage >= 40:
    print("Grade D")
else:
    print("Fail")

# Q.5 : Write a Python program that accepts a number from the user and:
# Checks whether the number is even or odd, Checks whether the number is positive, negative, or zero, Checks whether the number is divisible by both 3 and 5.
# Display the appropriate results.

# Ans : 
# chcecking whether the number is even or odd.
number = int(input("Enter number: "))
if number % 2 == 0 :
    print("Number is Even")
else:
    print("Number is Odd")
# checking whether the number is positive, negative or zero.
if number > 0:
    print("The number is Positive")
elif number < 0:
    print("The number is Negative")
else :
    print("The number is Zero")
# checking whether the number is divisible by both 3 and 5.
if number % 3 == 0 and number % 5 == 0 :
    print("The number is divisible by both 3 and 5")
else:
    print("The number is not divisible by both 3 and 5")

## Part 2 – Real-World Problem Solving

# Q.1 : A teacher wants to maintain students' marks in a class.
# Write a Python program that:
# Stores student names and their marks in a dictionary, Accepts marks of multiple students., Calculates the average marks of the class, Displays the student who scored the highest marks, Displays whether each student has passed or failed (passing marks: 40).

# Ans : 
student = {}
n = int(input("Enter number of students: "))
for i in range(n):
  name = input("Enter student's name: ")
  marks = int(input("Enter students's marks: "))
  student[name] = marks
average = sum(student.values() / len(student))
print("Average marks of students: ",average)
highest_marks = max(student.values())
for name, marks in student.items():
    if marks == highest_marks:
        print("Highest marks: ", name, "with", marks, "marks")
for name, marks in student.items():
    if marks >= 40 :
        print("Pass")
    else:
        print("Fail")

# Q.2 : Imagine you are developing a simple shopping billing system.
# Write a Python program that:
# Stores product names and prices in a dictionary, Allows customers to select multiple products, Accepts the quantity of each product, Calculates the total bill, Applies a 10% discount if the total bill exceeds ₹2,000.

# Ans : 
products = { "Pen" : 10, "Book" : 300, "mouse" : 500, "Bag" : 300}
print("Available Products: ")
for item,price in products.items():
    print("Items: ","$",price)
total = 0
n = int(input("Enter number of products you want to buy: "))
for i in range(n):
    choice = input("Which product do you wanna buy: ")
    if choice in products:
        quantity = int(input("Enter quantity: "))
        total = total + products[choice] * quantity
    else:
        print("Product not available")
print("Total bill: $", total)

if total > 2000:
    discount = total * 10 / 100
    total = total - discount
    print("Discount (10%): %", discount)
    print("Final bill after discount: ₹", total)
else:
    print("No discount applied")
    print("Final bill: $", total)

# Q.3 : You want to track your daily expenses for one week.
# Write a Python program that:
# Stores seven days' expenses in a list, Calculates total weekly expenditure, Finds the highest and lowest expenses, Calculates average daily expenditure, Displays the days on which expenses exceeded ₹500.

# Ans : 
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
expense = []
for day in days:
    amount = float(input("Enter expense for " + day + ": "))
    expense.append(amount)
total = sum(expense)
print("Total Weekly Expenditure: ",total)
highest = max(expense)
print("Highes Expenditure: ",highest)
lowest = min(expense)
print("Lowest Expenditure: ",lowest)
average = total / 7
print("Average: ",average)
print("Days with expenses above $500:")
for i in range(7):
    if expense[i] > 500:
        print(days[i], ": $", expense[i])

# Q.4 : A restaurant wants to create a simple food ordering system.
# Write a Python program that:
# Stores food items and their prices in a dictionary,  Displays the available food menu, Allows customers to select multiple food items, Checks whether the selected food item is available, Calculates and displays the final bill.

# Ans: 
food = { "donut" : 100, "pizza" : 200, "fries" : 70, "coffee" : 50}
for item,price in food.items():
    print(item,": $", price)
total = 0
n = int(input("what do you want to order? "))
for i in range(n):
    choice = input("Enter food item: ").lower()

    if choice in food:
        total = total + food[choice]
        print(choice, "added")
    else:
        print(choice, "Not available, Pls choose something else")

print("Total Bill: $", total)


# Q.5 : A college is organizing a technical event and wants to maintain student registrations.
# Write a Python program that:
# Stores registered student names in a set, Allows new students to register, Prevents duplicate registrations, Checks whether a particular student is registered, Displays the total number of registered students.

# Ans : 
registere_names = ("sania","Saroj","Indumati")
n = int(input("How many students want to register: "))
for i in range(n):
    name = input("Enter student name: ").lower()
    if name in registere_names:
        print(name, "is already registered")
    else:
        registere_names.add(name)
        print(name, "registered")
search = input("Enter a name to check registration: ").lower()
if search in registere_names:
    print(search, "is registered")
else:
    print(search, "is not registered")
print("Total registered students: ", len(registere_names))
