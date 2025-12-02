# TASK 25 – COMBINED OPERATORS

def get_number(prompt):
    """
    Repeatedly ask the user for a valid number.
    If the user enters a letter or invalid input, show a warning message.
    """
    while True:
        value = input(prompt)
        try:
            return float(value)
        except ValueError:
            print("Invalid input. Please enter a NUMBER, not a letter.")

# ask for numbers using the safe input function
num1 = get_number("Enter first number: ")
num2 = get_number("Enter second number: ")

print("\n--- Operator Results ---")
print("num1 + num2 =", num1 + num1)
print("num1 - num2 =", num1 - num2)
print("num1 * num2 =", num1 * num2)

# avoid division by zero
if num2 != 0:
    print("num1 / num2 =", num1 / num2)
    print("num1 // num2 =", num1 // num2)
    print("num1 % num2 =", num1 % num2)
else:
    print("Can't divide by zero.")

print("num1 ** num2 =", num1 ** num2)

# Even/odd checks - only meaningful for integers
print("\n--- Even / Odd Checks (converted to int) ---")

n1_int = int(num1)
n2_int = int(num2)

if n1_int % 2 == 0:
    print(f"{n1_int} is even")
else:
    print(f"{n1_int} is odd")

if n2_int % 2 == 0:
    print(f"{n2_int} is even")
else:
    print(f"{n2_int} is odd")



# TASK 26 – BINARY + LAMBDA

numbers = [3, 5, 12, 7]

# lambda to double each number
double = lambda x: x * 2

doubled_numbers = [double(n) for n in numbers]

print("--- Original numbers ---")
for n in numbers:
    print(f"{n} -> binary: {bin(n)}")

print("\n--- Doubled numbers ---")
for n in doubled_numbers:
    print(f"{n} -> binary: {bin(n)}")


# TASK 27 – STRING + LOGIC + CASTING

from datetime import datetime

year_of_birth_str = input("Enter your year of birth (e.g. 1990): ")

# casting from string to int
year_of_birth = int(year_of_birth_str)

current_year = datetime.now().year
age = current_year - year_of_birth

print(f"You are {age} years old.")

if age < 18:
    print("You are a minor.")
else:
    print("You are an adult.")


# TASK 28 – OPERATOR PRECEDENCE

result = (10 + 3 * 5) ** 2 / (4 % 3 + 1)
print("Result of (10 + 3 * 5)**2 / (4 % 3 + 1) =", result)

# Optional explanation in comments:
# 3 * 5 = 15
# 10 + 15 = 25
# 4 % 3 = 1
# 1 + 1 = 2
# 25 ** 2 = 625
# 625 / 2 = 312.5


# TASK 29 – CONDITIONAL CALCULATOR

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

if op == "+":
    result = num1 + num2
    print("Result:", result)
elif op == "-":
    result = num1 - num2
    print("Result:", result)
elif op == "*":
    result = num1 * num2
    print("Result:", result)
elif op == "/":
    if num2 != 0:
        result = num1 / num2
        print("Result:", result)
    else:
        print("Error: division by zero is not allowed.")
else:
    print("Invalid operator. Please use +, -, * or /.")


# TASK 30 – MINI PROGRAM
# Simple grade report program

# 1. Variables (strings and numbers)
student_name = input("Enter student name: ")

score1 = float(input("Enter score 1: "))
score2 = float(input("Enter score 2: "))
score3 = float(input("Enter score 3: "))

# 2. Operators: sum and division to compute average
total = score1 + score2 + score3
average = total / 3

# 3. Lambda + rounding
round_to_two = lambda x: round(x, 2)
average_rounded = round_to_two(average)

# 4. Logic + conditionals to classify performance
if average_rounded >= 90:
    grade = "A"
elif average_rounded >= 80:
    grade = "B"
elif average_rounded >= 70:
    grade = "C"
elif average_rounded >= 60:
    grade = "D"
else:
    grade = "F"

# pass / fail using conditionals and logic
if average_rounded >= 60:
    status = "PASS"
else:
    status = "FAIL"

# 5. Print formatted summary
print("\n===== GRADE REPORT =====")
print(f"Student: {student_name}")
print(f"Scores: {score1}, {score2}, {score3}")
print(f"Total: {total}")
print(f"Average (rounded): {average_rounded}")
print(f"Letter grade: {grade}")
print(f"Status: {status}")
print("========================")
