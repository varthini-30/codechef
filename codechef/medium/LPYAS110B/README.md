# LPYAS110B

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Write a program that uses a while loop to find no. of vowels in given input string of lowercase latin letters.

 **Note:** Vowels in lowercase latin letters are: **a**, **e**, **i**, **o** and **u**.

### Input Format
- The only line of input contains a string.
### Output Format
- The only line of output contains a single integer - The count of vowels in the input string.
### Sample 1:
Input
Output
```
codechef
```
```
3
```
### Explanation:

codechef has 3 vowels: **o**, **e** and another **e**

## Solution

**Language:** Python  
**Runtime:** 0.00 s  
**Memory:** N/A  
**Submitted:** 2027-01-01T07:42:37.722Z  

```py
# cook your dish here
n=input()
count=0
for i in n:
    if i in "[a,e,i,o,u,A,E,I,O,U]":
        count+=1
print(count)
```

---

[View on CodeChef](https://www.codechef.com/problems/LPYAS110B)