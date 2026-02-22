
def calculator(num1, num2, operator):
    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':
        result = num1 * num2
    elif operator == '/':
        if num2 == 0:
            return "Division by zero"
        result = num1 / num2
    else:
        return "Operation not supported"
    return result


listofInput = input('Input:').split(",")
print(listofInput)
num1 = int(listofInput[0])
num2 = int(listofInput[1])
operator = listofInput[-1]

output = calculator(num1, num2, operator)
print("Output:")
print(f"Result={(output)}")
if output>=0:
    print("positive")
elif output<=0:
    print("negative")
else:
    print("zero")
