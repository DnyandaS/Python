# arithmetic operators
num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))
print("addition: ", num1 + num2)
print("subtraction: ", num1 - num2)
print("division: ", num1 / num2)
print("floor division: ", num1 // num2)
print("modulo: ", num1 % num2)
print("multiplication: ", num1 * num2)
print("exponentiation: ", num1 ** num2)

# relational operator
print(num1 > num2)
print(num1 < num2)
print(num1 == num2)
print(num1 <= num2)
print(num1 >= num2)
print(num1 != num2)

# logical operator
print(True and False)
print(True or False)
print(not True)

# assignment operators
x = 10
x += 5
print(x)
x -= 2
print(x)
x *= 3
print(x)
x /= 2
print(x)
x //= 4
print(x)
x **= 2
print(x)
x %= 2
print(x)

# membership operator
a = "apple"
print("a" in a)
print(3 not in [1, 2, 3])

# identity operator
a = [1,2]
b = [1,5]
print(a is b)
print(a is not b)