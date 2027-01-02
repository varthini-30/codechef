def calculate_power(base, exponent):
    #write your code here
    m=base**exponent
    return m
    
def main():
    base, exponent = map(int, input().split())
    result = calculate_power(base, exponent)
    print(result)


main()
