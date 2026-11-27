# ==========================================================
#          PYTHON FUNDAMENTALS TUTORIAL PROGRAM
# ==========================================================

print("==========================================================")
print("             PYTHON FUNDAMENTALS TUTORIAL")
print("==========================================================")

print("\nWelcome to the Python Fundamentals Tutorial!")
print("This program will teach you the basic concepts of Python.")

input("\nPress ENTER to start")

# ==========================================================
# LESSON 1: BASIC SYNTAX
# ==========================================================

print("\n==========================================================")
print("LESSON 1: PYTHON BASIC SYNTAX")
print("==========================================================")

print("""
Python syntax is the set of rules used to write Python code.

Some basic Python syntax includes:

print()       - displays output
input()       - gets information from the user
=             - assigns a value
#             - creates a comment
if            - makes a decision
for           - creates a loop
while         - creates a loop
""")

print("Hello, Python!")

name = "Juan"
age = 18

print("Name:", name)
print("Age:", age)

input("\nPress ENTER to continue")

# ==========================================================
# LESSON 2: ARITHMETIC OPERATORS AND EXPRESSIONS
# ==========================================================

print("\n==========================================================")
print("LESSON 2: ARITHMETIC OPERATORS AND EXPRESSIONS")
print("==========================================================")

print("""
Arithmetic operators are used to perform calculations.

+    Addition
-    Subtraction
*    Multiplication
/    Division
%    Modulus
//   Floor Division
**   Exponentiation
""")

a = 10
b = 3

print("a =", a)
print("b =", b)

print("\nAddition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)
print("Floor Division:", a // b)
print("Exponentiation:", a ** b)

print("\nExample of an expression:")

result = 5 + 2 * 3

print("5 + 2 * 3 =", result)

print("""
Python follows the order of operations.

5 + 2 * 3
5 + 6
11
""")

input("Press ENTER to continue")

# ==========================================================
# LESSON 3: BASIC INPUT AND OUTPUT
# ==========================================================

print("\n==========================================================")
print("LESSON 3: BASIC INPUT AND OUTPUT")
print("==========================================================")

print("""
INPUT
-----
The input() function allows the user to enter information.

OUTPUT
------
The print() function displays information.
""")

student_name = input("Enter your name: ")

print("Hello,", student_name)

print("\nLet's get your age.")

student_age = int(input("Enter your age: "))

print("You are", student_age, "years old.")

print("\nLet's calculate your age next year.")

next_age = student_age + 1

print("Next year, you will be", next_age, "years old.")

input("\nPress ENTER to continue")

# ==========================================================
# LESSON 4: CONDITIONAL STATEMENTS
# ==========================================================

print("\n==========================================================")
print("LESSON 4: CONDITIONAL STATEMENTS")
print("==========================================================")

print("""
Conditional statements allow a program to make decisions.

The main conditional statements are:

if
elif
else
""")

age = int(input("Enter your age: "))

if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

print("\nLet's check your grade.")

grade = float(input("Enter your grade: "))

if grade >= 90:
    print("Excellent!")
elif grade >= 80:
    print("Very Good!")
elif grade >= 75:
    print("Passed!")
else:
    print("Failed.")

input("\nPress ENTER to continue")

# ==========================================================
# LESSON 5: LOGICAL OPERATORS
# ==========================================================
print("\n==========================================================")
print("LESSON 5: LOGICAL OPERATORS")
print("==========================================================")

print("""
Logical operators are used to combine conditions.

and
- Both conditions must be True.

or
- At least one condition must be True.

not
- Reverses True and False.
""")

print("\nExample of AND:")

age = int(input("Enter your age: "))
has_id = input("Do you have an ID? (yes/no): ")

if age >= 18 and has_id.lower() == "yes":
    print("You are allowed to enter.")
else:
    print("You are not allowed to enter.")

print("\nExample of OR:")

day = input("Enter a day: ")

if day.lower() == "saturday" or day.lower() == "sunday":
    print("It is the weekend!")
else:
    print("It is a weekday.")

print("\nExample of NOT:")

raining= input("Is it raining? (yes/no): ")

if not raining.lower() == "yes":
    print("You can go outside.")
else:
    print("Bring an umbrella.")

input("\nPress ENTER to continue")

# ==========================================================
# LESSON 6: INTRODUCTION TO ITERATION AND LOOPS
# ==========================================================

print("\n==========================================================")
print("LESSON 6: INTRODUCTION TO ITERATION AND LOOPS")
print("==========================================================")

print("""
Iteration means repeating a set of instructions.

Python has two common loops:

for loop
while loop
""")

print("\nFOR LOOP")
print("Numbers from 1 to 5:")

for number in range(1, 6):
    print(number)

print("\nFOR LOOP WITH CALCULATION")
print("Squares:")

for number in range(1, 6):
    square = number * number
    print(f" {number} x {number} = {square}")

input("\nPress ENTER to continue")

# ==========================================================
# WHILE LOOP
# ==========================================================

print("\n==========================================================")
print("WHILE LOOP")
print("==========================================================")

print("""
A while loop repeats while a condition is True.
""")

count = 1

while count <= 5:
    print("Count:", count)
    count = count + 1

input("\nPress ENTER to continue")

# ==========================================================
# BREAK
# ==========================================================
print("\n==========================================================")
print("USING BREAK")
print("==========================================================")

print("""
The break statement stops a loop.
""")

for number in range(1, 11):

    if number == 6:
        break

    print(number)

input("\nPress ENTER to continue")

# ==========================================================
# CONTINUE
# ==========================================================

print("\n==========================================================")
print("USING CONTINUE")
print("==========================================================")

print("""
The continue statement skips the current iteration.
""")

for number in range(1, 6):

    if number == 3:
        continue

    print(number)

input("\nPress ENTER to continue")

# ==========================================================
# FINAL ACTIVITY: SIMPLE CALCULATOR
# ==========================================================

print("\n==========================================================")
print("FINAL ACTIVITY: SIMPLE CALCULATOR")
print("==========================================================")

print("""
Let's create a simple calculator using
input, arithmetic operators, and conditions.
""")

number1 = float(input("Enter the first number: "))
number2 = float(input("Enter the second number: "))

print("\nChoose an operation:")
print("1 - Addition")
print("2 - Subtraction")
print("3 - Multiplication")
print("4 - Division")

operation = input("Enter your choice: ")

if operation == "1":

    answer = number1 + number2
    print("Answer:", answer)

elif operation == "2":

    answer = number1 - number2
    print("Answer:", answer)

elif operation == "3":

    answer = number1 * number2
    print("Answer:", answer)

elif operation == "4":

    if number2 != 0:
        answer = number1 / number2
        print("Answer:", answer)
    else:
        print("Cannot divide by zero.")

else:

    print("Invalid choice.")

input("\nPress ENTER to continue")

# ==========================================================
# FINAL ACTIVITY: MULTIPLICATION TABLE
# ==========================================================

print("\n==========================================================")
print("FINAL ACTIVITY: MULTIPLICATION TABLE")
print("==========================================================")

number = int(input("Enter a number: "))
print("\nMultiplication Table")

for i in range(1, 11):

    answer = number * i

    print(number, "x", i, "=", answer)

input("\nPress ENTER to continue...")

# ==========================================================
# FINAL QUIZ
# ==========================================================

print("\n==========================================================")
print("                    FINAL QUIZ")
print("==========================================================")

score = 0

# Question 1

print("\nQuestion 1")
print("Which function is used to display output?")
print("A. input()")
print("B. print()")
print("C. display()")

answer = input("Your answer: ")

if answer.upper() == "B":
    print("Correct!")
    score = score + 1
else:
    print("Incorrect. The answer is B.")
# Question 2

print("\nQuestion 2")
print("Which operator is used for multiplication?")
print("A. +")
print("B. *")
print("C. /")

answer = input("Your answer: ")

if answer.upper() == "B":
    print("Correct!")
    score = score + 1
else:
    print("Incorrect. The answer is B.")

# Question 3

print("\nQuestion 3")
print("Which statement is used to make a decision?")
print("A. if")
print("B. for")
print("C. print")

answer = input("Your answer: ")

if answer.upper() == "A":
    print("Correct!")
    score = score + 1
else:
    print("Incorrect. The answer is A.")

# Question 4

print("\nQuestion 4")
print("Which logical operator requires BOTH conditions to be True?")
print("A. or")
print("B. not")
print("C. and")

answer = input("Your answer: ")

if answer.upper() == "C":
    print("Correct!")
    score = score + 1
else:
    print("Incorrect. The answer is C.")

# Question 5

print("\nQuestion 5")
print("Which loop is commonly used with range()?")
print("A. for")
print("B. if")
print("C. else")

answer = input("Your answer: ")

if answer.upper() == "A":
    print("Correct!")
    score = score + 1
else:
    print("Incorrect. The answer is A.")

# ==========================================================
# FINAL SCORE
# ==========================================================

print("\n==========================================================")
print("                    FINAL SCORE")
print("==========================================================")

print("You scored", score, "out of 5.")

if score == 5:
    print("Excellent! You mastered the basics! 🎉")

elif score >= 3:
    print("Good job! Keep practicing.")

else:
    print("Keep studying and practicing Python.")

# ==========================================================
# SUMMARY
# ==========================================================

print("\n==========================================================")
print("                    LESSON SUMMARY")
print("==========================================================")

print("""
Congratulations! You completed the Python
Fundamentals Tutorial.

You learned:

1. BASIC SYNTAX
   - print()
   - input()
   - variables
   - comments

2. ARITHMETIC OPERATORS
   - +
   - -
   - *
   - /
   - %
   - //
   - **

3. INPUT AND OUTPUT
   - input()
   - print()
   - int()
   - float()

4. CONDITIONAL STATEMENTS
   - if
   - elif
   - else

5. LOGICAL OPERATORS
   - and
   - or
   - not

6. LOOPS
   - for
   - while
   - range()

7. LOOP CONTROL
   - break
   - continue

You have now learned the basic building
blocks of Python programming!
""")

print("==========================================================")
print("              END OF PYTHON TUTORIAL")
print("==========================================================")