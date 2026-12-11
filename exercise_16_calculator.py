number1 = float(input("Enter the first number: "))
number2 = float(input("Enter the second number: "))

oper = input("Enter + or - or / or *: ")

if oper == "/" and number2 == 0:
    result = "Division by zero"

elif oper == "+":
    result = number1 + number2

elif oper == "-":
    result = number1 - number2

elif oper == "/":
    result = number1 / number2

elif oper == "*":
    result = number1 * number2

else:
    result = "Invalid operator"

print(result)
