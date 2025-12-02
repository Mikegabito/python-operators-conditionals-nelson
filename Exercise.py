# TASK 1 – LOGIC OPERATORS
a = True
b = False
c = True

print("a and b:", a and b)       # False
print("a and c:", a and c)       # True
print("a or b:", a or b)         # True
print("not a:", not a)           # False
print("not b:", not b)           # True
print("(a and b) or c:", (a and b) or c)  # True

# TASK 2 – LOGIC PRACTICE
is_member = True
has_coupon = False

discount_applies = is_member or has_coupon
print("Discount applies:", discount_applies)

# TASK 3 – BINARY OPERATORS
print("5 & 3:", 5 & 3)   # bitwise AND
print("5 | 3:", 5 | 3)   # bitwise OR
print("5 ^ 3:", 5 ^ 3)   # bitwise XOR
print("5 << 1:", 5 << 1) # left shift
print("5 >> 1:", 5 >> 1) # right shift

# TASK 4 – BINARY CONVERSIONS
number = 13
binary_str = bin(number)  # '0b1101'
print("Binary of", number, "is:", binary_str)

# remove '0b' when converting back
back_to_int = int(binary_str, 2)
print("Back to int:", back_to_int)


# TASK 5 – LAMBDA OPERATORS
square = lambda x: x ** 2
sum_two = lambda a, b: a + b
is_even = lambda n: n % 2 == 0

print("Square of 4:", square(4))
print("Sum of 3 and 5:", sum_two(3, 5))
print("Is 10 even?:", is_even(10))


# TASK 6 – LAMBDA SORTING
people = [("Alice", 25), ("Bob", 19), ("Eve", 30)]

people_sorted = sorted(people, key=lambda person: person[1])
print("Sorted by age:", people_sorted)


# TASK 7 – OPERATOR PRECEDENCE
expression = 5 + 3 * 2 ** 2 / 2
print("Result:", expression)

# Steps in comments:
# 2 ** 2 = 4
# 3 * 4 = 12
# 12 / 2 = 6.0
# 5 + 6.0 = 11.0

# TASK 8 – OPERATORS 1
x = 10
y = 3

print("x + y:", x + y)
print("x - y:", x - y)
print("x * y:", x * y)
print("x / y:", x / y)
print("x // y:", x // y)
print("x % y:", x % y)
print("x ** y:", x ** y)

# TASK 9 – OPERATORS 2 (BMI)
weight = 70      # kg
height = 1.75    # meters

bmi = weight / height ** 2
print("BMI:", bmi)

# TASK 10 – OPERATORS 3
num = 5
num = num + 10
num = num * 3
num = num - 5
print("Final result:", num)


# TASK 11 – OPERATORS 4
a = 7
b = 3
print("Before swap:", a, b)

a = a + b   # a = 10
b = a - b   # b = 7
a = a - b   # a = 3

print("After swap:", a, b)


# TASK 12 – OPERATORS 5
x = 15
y = 4

print("x // y:", x // y)
print("x % y:", x % y)
print("(x + y) * (x - y):", (x + y) * (x - y))


# TASK 13 – OPERATORS 6
a = 8
b = 12
c = 20

average = (a + b + c) / 3
print("Average:", average)

# TASK 14 – OPERATORS 7
price_a = 4.99
price_b = 7.49
tax = 0.12  # 12%

subtotal = price_a + price_b
total = subtotal * (1 + tax)

print("Subtotal:", subtotal)
print("Total with tax:", total)


# TASK 15 – OPERATORS 8
P = 1000   # principal
r = 0.05   # 5% interest per period
t = 3      # periods

A = P * (1 + r) ** t
print("Amount after interest:", A)

# TASK 16 – CASTING
s1 = "123"
s2 = "45.9"
n1 = 100

n1_int = int(s1)
n2_float = float(s2)
n1_str = str(n1)

print(n1_int, type(n1_int))
print(n2_float, type(n2_float))
print(n1_str, type(n1_str))

# TASK 17 – CASTING PRACTICE
age_str = input("Enter your age: ")
age_int = int(age_str)
age_in_5_years = age_int + 5
print("In 5 years you will be:", age_in_5_years)


# TASK 18 – ROUNDING
num = 4.456

print("Nearest integer:", round(num))
print("1 decimal:", round(num, 1))
print("2 decimals:", round(num, 2))


# TASK 19 – ROUNDING PRACTICE
numbers = [4.67, 5.12, 3.49]
rounded = [round(n, 1) for n in numbers]
print("Rounded to 1 decimal:", rounded)

# TASK 20 – CONDITIONAL STATEMENTS BASIC
score = 78

if score >= 60:
    print("Pass")
else:
    print("Fail")


# TASK 21 – CONDITIONAL CHAINS
temperature = 18

if temperature < 0:
    print("Freezing")
elif 0 <= temperature <= 15:
    print("Cold")
elif 16 <= temperature <= 25:
    print("Warm")
else:
    print("Hot")


# TASK 22 – CONDITIONAL & OPERATORS
age = 19
has_id = True

if age >= 18 and has_id:
    print("Entry allowed")
else:
    print("Entry denied")


# TASK 23 – NESTED CONDITIONALS
income = 35000
credit_score = 670

if income >= 30000:
    if credit_score >= 650:
        print("Loan approved")
    else:
        print("Loan denied: credit score too low")
else:
    print("Loan denied: income too low")


# TASK 24 – MINI PROJECT – CONDITIONALS
correct_username = "admin"
correct_password = "1234"

username = input("Username: ")
password = input("Password: ")

if username == correct_username:
    if password == correct_password:
        print("Login successful")
    else:
        print("Incorrect password")
else:
    print("Unknown username")


