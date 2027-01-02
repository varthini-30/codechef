# Update the program below to solve the problem

t = int(input())            
for i in range(t):          
    A, C = map(int, input().split())
    d=A+C
    if d%2!=0:
        print("-1")
    else:
        print(d//2)