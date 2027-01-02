# Update the function below
def calculator(num1, num2, operator):
    if operator=='+':
        return num1+num2
    elif operator=='-':
        return num1-num2
    elif operator=='*':
        return num1*num2
    elif operator=='/':
        if num2==0:
            return "Cannot divide by zero"
        return num1/num2

num1, num2 = map(int, input().split())
operator = input()
result = calculator(num1, num2, operator)
print(result)