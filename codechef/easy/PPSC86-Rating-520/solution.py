# Update the '_' to solve the problem

n = int(input())
factorial = 1
i = 1

while i <= n:
    factorial = i*factorial
    i=i+1
    
print(factorial)