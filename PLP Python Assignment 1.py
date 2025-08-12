a = float(input("enter the first number:"))
b = float(input("enter the second number:"))
sign = input("enter the operation:")
if sign == "+":
    result = a + b
    print(result)
elif sign == "-":
    result = a - b
    print(result)
elif sign == "*":
    result = a*b
    print(result)
elif sign == a/b:
    result = a/b
    print(result)
else:
    print("Invalid Opearation, please try again")