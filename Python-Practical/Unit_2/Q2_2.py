# Name: Niranjan Yadav
# Roll No: RU-25-10895
# Unit: 2 | Question: 2.2
# Functional Data Pipeline & Recursive Toolkit

operation_count = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def greet(message="Welcome", name="Student"):
    global operation_count
    operation_count += 1
    print(message + ",", name)

def add_operation(a, b=0):
    global operation_count
    operation_count += 1
    return a + b

def data_pipeline(numbers):
    clean = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    squared = list(map(lambda x: x ** 2, evens))
    discounted = list(map(lambda x: round(x * 0.90, 2), squared))
    return clean, evens, squared, discounted

while True:
    print("\n1 Fibonacci  2 Factorial  3 Recursive list sum")
    print("4 Recursive binary search  5 Scope/default/keyword demo")
    print("6 Lambda-map-filter pipeline  0 Exit")
    choice = input("Choose: ")

    if choice == "1":
        n = int(input("How many Fibonacci terms? "))
        print([fibonacci(i) for i in range(max(0, n))])
        operation_count += 1
    elif choice == "2":
        n = int(input("Enter a non-negative integer: "))
        if n < 0:
            print("Enter a non-negative number.")
        else:
            print("Factorial:", factorial(n))
            operation_count += 1
    elif choice == "3":
        values = list(map(int, input("Enter numbers separated by spaces: ").split()))
        print("Recursive sum:", recursive_sum(values))
        operation_count += 1
    elif choice == "4":
        values = sorted(map(int, input("Enter numbers separated by spaces: ").split()))
        target = int(input("Target: "))
        print("Index:", recursive_binary_search(values, target))
        operation_count += 1
    elif choice == "5":
        greet()
        greet(name="Niranjan", message="Hello")
        print("Addition:", add_operation(10, b=20))
        print("Global operation count:", operation_count)
    elif choice == "6":
        numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
        clean, evens, squared, discounted = data_pipeline(numbers)
        print("Non-negative:", clean)
        print("Even numbers:", evens)
        print("Squared:", squared)
        print("After 10% discount:", discounted)
        operation_count += 1
    elif choice == "0":
        print("Total operations executed:", operation_count)
        break
    else:
        print("Invalid choice.")
