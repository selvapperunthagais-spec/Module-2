import math

# ==============================================================================
# Module 2 - All 5 Python Programs
# ==============================================================================

# ------------------------------------------------------------------------------
# 1. Built-in Functions-Binary Conversion
# ------------------------------------------------------------------------------
def q1_binary_conversion():
    print("--- 1. Binary Conversion ---")
    a = 16
    print("Binary of", a, "is:", bin(a))


# ------------------------------------------------------------------------------
# 2. Functions: Modulo Calculator
# ------------------------------------------------------------------------------
def result(a, b):
    mod = a % b
    print("Modulo result:", mod)


def q2_modulo_calculator():
    print("\n--- 2. Modulo Calculator ---")
    a = int(input("Enter first integer: "))
    b = int(input("Enter second integer: "))
    result(a, b)


# ------------------------------------------------------------------------------
# 3. Lambda Function: Addition of Two Numbers
# ------------------------------------------------------------------------------
def q3_lambda_addition():
    print("\n--- 3. Lambda Addition ---")
    a = int(input("Enter first integer: "))
    b = int(input("Enter second integer: "))
    f = lambda x, y: x + y
    print("Sum:", f(a, b))


# ------------------------------------------------------------------------------
# 4. Looping(Patterns)-Pascal's Triangle Generator
# ------------------------------------------------------------------------------
def q4_pascals_triangle():
    print("\n--- 4. Pascal's Triangle ---")
    rows = int(input("Enter number of rows: "))
    for n in range(rows):
        print(" " * (rows - n - 1), end="")
        for k in range(n + 1):
            val = math.factorial(n) // (math.factorial(k) * math.factorial(n - k))
            print(val, end=" ")
        print()


# ------------------------------------------------------------------------------
# 5. Loops-Palindrome Number Check
# ------------------------------------------------------------------------------
def q5_palindrome_number():
    print("\n--- 5. Palindrome Number Check ---")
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


if __name__ == "__main__":
    q1_binary_conversion()
    q2_modulo_calculator()
    q3_lambda_addition()
    q4_pascals_triangle()
    q5_palindrome_number()
