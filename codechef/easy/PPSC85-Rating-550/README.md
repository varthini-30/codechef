# PPSC85 - Rating 550

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Sum of N Integers

Listen

Chef was given an integer input N.

He wants to write a code using `while` loops to output the sum of all integers from 1 to $N$. Help him complete the code by filling in the blanks.

### Sample 1:
Input
Output
```
5
```
```
15
```
### Sample 2:
Input
Output
```
10
```
```
55
```

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2027-01-01T05:33:35.206Z  

```py
# cook your dish here
num=int(input())
total=0
i=0
while i<=num:
    total=i+total
    i=i+1
print(total)
```

---

[View on CodeChef](https://www.codechef.com/problems/PPSC85)