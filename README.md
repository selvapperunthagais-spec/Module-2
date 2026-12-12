# Module 2 - Functions, Lambda & Loops

All 5 completed Python programs are combined in [`Module2.py`](./Module2.py), with full record solutions and output screenshots below.

---

## 1. Built-in Functions - Binary Conversion

### Aim
To write a Python program to convert the number `16` into its binary representation using `bin()`.

### Algorithm
- Assign `16` to variable `a`.
- Use `bin(a)` to convert to binary and print the result.

### Program
```python
a = 16
print("Binary of", a, "is:", bin(a))
```

### Output
![1. Built-in Functions - Binary Conversion Output](./M2_output1.png)

### Result
The number 16 was converted into binary representation successfully.

---

## 2. Functions - Modulo Calculator

### Aim
To write a Python program that defines a function `result(a, b)` which computes and prints the modulo using `%`.

### Algorithm
- Define function `result(a, b)` to compute and print `a % b`.
- Read two integer inputs from the user and call `result(a, b)`.

### Program
```python
def result(a, b):
    mod = a % b
    print("Modulo result:", mod)

a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))
result(a, b)
```

### Output
![2. Functions - Modulo Calculator Output](./M2_output2.png)

### Result
The modulo calculator function was executed and verified successfully.

---

## 3. Lambda Function - Addition of Two Numbers

### Aim
To write a Python program that defines a lambda function to add two numbers.

### Algorithm
- Read two integer inputs `a` and `b` from the user.
- Define `f = lambda x, y: x + y` and print `f(a, b)`.

### Program
```python
a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))
f = lambda x, y: x + y
print("Sum:", f(a, b))
```

### Output
![3. Lambda Function - Addition of Two Numbers Output](./M2_output3.png)

### Result
The lambda function added two numbers and displayed the sum successfully.

---

## 4. Looping (Patterns) - Pascal's Triangle Generator

### Aim
To write a Python program that generates Pascal's Triangle for the user-specified number of rows.

### Algorithm
- Read the number of rows from the user.
- For each row `n`, print leading spaces and compute `C(n, k) = n! / (k!(n-k)!)`.

### Program
```python
import math

rows = int(input("Enter number of rows: "))
for n in range(rows):
    print(" " * (rows - n - 1), end="")
    for k in range(n + 1):
        val = math.factorial(n) // (math.factorial(k) * math.factorial(n - k))
        print(val, end=" ")
    print()
```

### Output
![4. Looping (Patterns) - Pascal's Triangle Generator Output](./M2_output4.png)

### Result
Pascal's Triangle was generated and printed successfully.

---

## 5. Loops - Palindrome Number Check

### Aim
To write a Python program that checks whether a given number is a palindrome using a `while` loop.

### Algorithm
- Read `num` and copy it to `temp`; initialize `rev = 0`.
- Reverse digits using `while temp > 0`.
- Compare `rev` with `num` and print whether it is a palindrome.

### Program
```python
num = int(input("Enter a number: "))
temp = num
rev = 0
while temp > 0:
    rev = (10 * rev) + (temp % 10)
    temp = temp // 10
if rev == num:
    print(num, "is a palindrome")
else:
    print(num, "is not a palindrome")
```

### Output
![5. Loops - Palindrome Number Check Output](./M2_output5.png)

### Result
The palindrome number check was executed and verified successfully.

---
