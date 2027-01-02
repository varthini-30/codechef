# LPYASM16

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You were given a shopping list of fruits and their prices. The shopping list has been stored in the form of a dictionary. However, some of the items in the shopping list need to be removed and replaced with new items.

You need to write the code to perform the following

- Accept user input
- the Fruit to be removed
- the Fruit and its price to be added
- Update the dictionary with the new Fruit and its price
- Print the dictionary to the console.

Check the output below for further clarity.

### Sample 1:
Input
Output
```
apple
mango 1.1
```
```
{'banana': 0.75, 'orange': 0.8, 'mango': 1.1}
```
### Sample 2:
Input
Output
```
orange
jackfruit 1.2
```
```
{'apple': 0.5, 'banana': 0.75, 'jackfruit': 1.2}
```

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2027-01-02T14:43:44.977Z  

```py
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
```

---

[View on CodeChef](https://www.codechef.com/problems/LPYASM16)