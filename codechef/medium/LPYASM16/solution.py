# Update your code below
fruit_prices = {
    "apple": 0.50,
    "banana": 0.75,
    "orange": 0.80
}

a=input()
b,c=input().split()
fruit_prices.pop(a)
fruit_prices[b]=float(c)
print(fruit_prices)