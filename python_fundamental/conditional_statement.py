# if-else  statement
num1 = int(input("Enter num1: "))
if num1 >= 0 :
    print("num1 is greater than zero")
else:
    print("num1 is smaller than zero")



# if-elif-else
marks = int(input("Enter marks: "))
if marks >= 90 :
    print("top score")
elif marks >= 70:
    print("average marks")
elif marks >=50:
    print("you should focuse on your studies")
else:
    print("fail")



# nested conditionals
age = int(input("Enter your age: "))
id_card = True
if age >= 18 :
    if id_card :
        print("You may enter")
else:
    print("Recheck your age")


# conditional(ternery), one-line, if-else:
age = (int(input("Enter age: ")))
status = "Adult" if age >= 18 else "Minor"
print(status)

# match case: alternative to multiple if else
day = int(input("Enter day number: "))
match day:
    case 1 :
        print("Monday")
    case 2 :
        print("Tuesday")
    case 3 : 
        print("Wednesday")
    case 4 :
        print("Thursday")
    case 5 :
        print("Friday")
    case 6 : 
        print("Saturday")
    case 7 :
        print("Sunday")
