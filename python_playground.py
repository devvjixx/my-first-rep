
"""
PYTHON PLAYGROUND
A practical demonstration of Python fundamentals.
Created as a learning project.
"""

import math
import random
from datetime import datetime


# ==================================================
# 1. VARIABLES, DATA TYPES AND TYPE CONVERSION
# ==================================================

def variables_demo():
    print("\n--- VARIABLES AND DATA TYPES ---")

    name = "Debjit"
    age = 19
    height = 1.77
    is_student = True

    print("Name:", name)
    print("Age:", age)
    print("Height:", height)
    print("Student:", is_student)

    print("\nData types:")

    print(type(name))
    print(type(age))
    print(type(height))
    print(type(is_student))

    number = "100"
    converted_number = int(number)

    print("\nOriginal:", number, type(number))
    print("Converted:", converted_number,
          type(converted_number))


# ==================================================
# 2. OPERATORS
# ==================================================

def operators_demo():
    print("\n--- OPERATORS ---")

    a = 20
    b = 6

    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)
    print("Division:", a / b)
    print("Floor division:", a // b)
    print("Modulus:", a % b)
    print("Exponent:", a ** b)

    print("\nComparison:")

    print(a > b)
    print(a < b)
    print(a == b)
    print(a != b)

    print("\nLogical operators:")

    print(a > 10 and b < 10)
    print(a > 30 or b < 10)
    print(not (a == b))


# ==================================================
# 3. INPUT AND OUTPUT
# ==================================================

def input_demo():
    print("\n--- INPUT AND OUTPUT ---")

    name = input("Enter your name: ")

    try:
        age = int(input("Enter your age: "))

        print(f"Hello, {name}!")
        print(f"You are {age} years old.")

    except ValueError:
        print("Please enter a valid whole number.")


# ==================================================
# 4. CONDITIONAL STATEMENTS
# ==================================================

def conditions_demo():
    print("\n--- CONDITIONAL STATEMENTS ---")

    try:
        number = int(input("Enter a number: "))

        if number > 0:
            print("Positive number")

        elif number < 0:
            print("Negative number")

        else:
            print("Zero")

        if number % 2 == 0:
            print("Even number")

        else:
            print("Odd number")

    except ValueError:
        print("Invalid input.")


# ==================================================
# 5. LOOPS
# ==================================================

def loops_demo():
    print("\n--- LOOPS ---")

    print("FOR LOOP:")

    for number in range(1, 6):
        print(number)

    print("\nWHILE LOOP:")

    counter = 1

    while counter <= 5:
        print(counter)
        counter += 1

    print("\nMULTIPLICATION TABLE:")

    number = 7

    for i in range(1, 11):
        print(f"{number} x {i} = {number * i}")


# ==================================================
# 6. STRINGS
# ==================================================

def strings_demo():
    print("\n--- STRINGS ---")

    text = "Python Programming"

    print("Original:", text)
    print("Uppercase:", text.upper())
    print("Lowercase:", text.lower())
    print("Length:", len(text))
    print("Replace:", text.replace("Python", "Java"))
    print("Starts with Python:", text.startswith("Python"))
    print("Contains Programming:", "Programming" in text)

    print("First character:", text[0])
    print("Last character:", text[-1])
    print("First six characters:", text[:6])


# ==================================================
# 7. DATA STRUCTURES
# ==================================================

def data_structures_demo():
    print("\n--- LISTS ---")

    languages = ["Python", "Java", "C", "C++"]

    languages.append("JavaScript")
    print("Languages:", languages)

    languages.remove("C")
    print("After removal:", languages)

    print("\n--- TUPLES ---")

    coordinates = (10, 20, 30)

    print("Coordinates:", coordinates)
    print("First element:", coordinates[0])

    print("\n--- SETS ---")

    numbers = {1, 2, 3, 3, 4, 4, 5}

    print("Unique numbers:", numbers)

    numbers.add(6)
    print("After adding:", numbers)

    print("\n--- DICTIONARIES ---")

    student = {
        "name": "Debjit",
        "course": "CSE AIML",
        "college": "VIT-AP"
    }

    print("Student:", student)
    print("Name:", student["name"])

    student["year"] = 1

    print("Updated dictionary:", student)


# ==================================================
# 8. FUNCTIONS
# ==================================================

def greet(name):
    return f"Hello, {name}!"


def add(a, b):
    return a + b


def factorial(number):
    if number < 0:
        raise ValueError("Factorial is undefined for negatives.")

    result = 1

    for i in range(1, number + 1):
        result *= i

    return result


def functions_demo():
    print("\n--- FUNCTIONS ---")

    print(greet("Debjit"))

    print("Addition:", add(15, 25))

    print("Factorial of 5:", factorial(5))


# ==================================================
# 9. RECURSION AND LAMBDA
# ==================================================

def recursive_factorial(number):
    if number < 0:
        raise ValueError("Negative input not allowed.")

    if number == 0 or number == 1:
        return 1

    return number * recursive_factorial(number - 1)


def recursion_demo():
    print("\n--- RECURSION ---")

    print("Factorial of 5:",
          recursive_factorial(5))

    print("\n--- LAMBDA ---")

    square = lambda x: x ** 2

    print("Square of 8:", square(8))

    numbers = [5, 2, 9, 1, 7]

    print("Original:", numbers)
    print("Sorted:", sorted(numbers))


# ==================================================
# 10. OBJECT-ORIENTED PROGRAMMING
# ==================================================

class Student:

    def __init__(self, name, course):
        self.name = name
        self.course = course

    def introduce(self):
        print(f"My name is {self.name}.")
        print(f"I study {self.course}.")


def oop_demo():
    print("\n--- OBJECT-ORIENTED PROGRAMMING ---")

    student1 = Student("Debjit", "CSE AIML")

    student1.introduce()


# ==================================================
# 11. EXCEPTION HANDLING
# ==================================================

def exception_demo():
    print("\n--- EXCEPTION HANDLING ---")

    try:
        a = int(input("Enter numerator: "))
        b = int(input("Enter denominator: "))

        result = a / b

        print("Result:", result)

    except ZeroDivisionError:
        print("Cannot divide by zero.")

    except ValueError:
        print("Please enter valid integers.")

    finally:
        print("Calculation completed.")


# ==================================================
# 12. FILE HANDLING
# ==================================================

def file_demo():
    print("\n--- FILE HANDLING ---")

    filename = "python_notes.txt"

    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write("My Python Learning Journey\n")
            file.write("Learning Python fundamentals.\n")
            file.write("Exploring GitHub and open source.\n")

        print("File created successfully.")

        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        print("\nFile contents:")
        print(content)

    except OSError as error:
        print("File operation failed:", error)


# ==================================================
# 13. COMPREHENSIONS AND BUILT-IN FUNCTIONS
# ==================================================

def advanced_basics_demo():
    print("\n--- COMPREHENSIONS ---")

    squares = [x ** 2 for x in range(1, 6)]

    print("Squares:", squares)

    even_numbers = [
        x for x in range(1, 21)
        if x % 2 == 0
    ]

    print("Even numbers:", even_numbers)

    print("\n--- BUILT-IN FUNCTIONS ---")

    numbers = [12, 5, 20, 8, 15]

    print("Length:", len(numbers))
    print("Sum:", sum(numbers))
    print("Maximum:", max(numbers))
    print("Minimum:", min(numbers))
    print("Sorted:", sorted(numbers))

    print("\n--- MATH MODULE ---")

    print("Square root of 144:", math.sqrt(144))
    print("Value of pi:", math.pi)

    print("\n--- RANDOM MODULE ---")

    print("Random number:", random.randint(1, 100))


# ==================================================
# 14. DATE AND TIME
# ==================================================

def datetime_demo():
    print("\n--- DATE AND TIME ---")

    now = datetime.now()

    print("Current date and time:", now)
    print("Current year:", now.year)
    print("Current month:", now.month)
    print("Current day:", now.day)


# ==================================================
# MAIN MENU
# ==================================================

def main():

    sections = {
        "1": ("Variables and Data Types", variables_demo),
        "2": ("Operators", operators_demo),
        "3": ("Input and Output", input_demo),
        "4": ("Conditional Statements", conditions_demo),
        "5": ("Loops", loops_demo),
        "6": ("Strings", strings_demo),
        "7": ("Data Structures", data_structures_demo),
        "8": ("Functions", functions_demo),
        "9": ("Recursion and Lambda", recursion_demo),
        "10": ("Object-Oriented Programming", oop_demo),
        "11": ("Exception Handling", exception_demo),
        "12": ("File Handling", file_demo),
        "13": ("Comprehensions and Built-ins", advanced_basics_demo),
        "14": ("Date and Time", datetime_demo)
    }

    while True:

        print("\n" + "=" * 45)
        print("          PYTHON PLAYGROUND")
        print("=" * 45)

        for key, (title, _) in sections.items():
            print(f"{key}. {title}")

        print("0. Exit")

        choice = input("\nChoose a section: ").strip()

        if choice == "0":
            print("Thanks for exploring Python!")
            break

        elif choice in sections:
            title, function = sections[choice]

            print(f"\nOpening: {title}")

            try:
                function()

            except Exception as error:
                print("An unexpected error occurred:", error)

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()