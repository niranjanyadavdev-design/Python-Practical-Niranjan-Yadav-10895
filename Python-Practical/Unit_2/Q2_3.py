# Name: Niranjan Yadav
# Roll No: RU-25-10895
# Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(choice, value, second=None):
    if choice == "1":
        if second == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return value / second
    if choice == "2":
        return value + second
    if choice == "3":
        return value - second
    if choice == "4":
        return value * second
    if choice == "5":
        return value ** second
    if choice == "6":
        if value < 0:
            raise NegativeSqrtError("Square root of a negative number is not supported.")
        return math.sqrt(value)
    if choice == "7":
        return math.log(value)
    if choice == "8":
        return math.sin(math.radians(value))
    if choice == "9":
        return math.cos(math.radians(value))
    raise ValueError("Invalid operation.")

while True:
    print("\n1 Divide 2 Add 3 Subtract 4 Multiply 5 Power")
    print("6 Square root 7 Natural log 8 Sin(degrees) 9 Cos(degrees) 0 Exit")
    choice = input("Choose operation: ")
    if choice == "0":
        break

    try:
        a = float(input("Enter first value: "))
        b = None
        if choice in {"1", "2", "3", "4", "5"}:
            b = float(input("Enter second value: "))
        result = calculate(choice, a, b)
    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as error:
        print("Calculation error:", error)
    else:
        print("Result:", result)
        history.append((choice, a, b, result))
    finally:
        print("Audit status: calculation attempt completed.")

print("\nValid calculation history:")
for item in history:
    print(item)
