def compute_value(a, b):
    # update your code below this line
    
    mul=a**2+2*a*b+b**2
    add=a+b
    print(mul)
    print(add)
t = 3
for _ in range(t):
    A, B = map(int, input().split())
    compute_value(A, B)
