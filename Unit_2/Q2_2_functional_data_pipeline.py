# Name: MANISH KUMAR PRADHAN | Roll No: RU-25-10776 | Unit: 2 | Question: 2.2
"""Functional Data Pipeline & Recursive Toolkit."""

operations = 0  # global operation counter

def fib(n):
    if n <= 1: return n
    return fib(n - 1) + fib(n - 2)

def factorial(n):
    if n <= 1: return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    if not values: return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    if high is None: high = len(values) - 1
    if low > high: return -1
    mid = (low + high) // 2
    if values[mid] == target: return mid
    if target < values[mid]: return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def tracked_add(a, b=0, *, label="addition"):
    global operations
    operations += 1
    print(f"{label}: {a} + {b} = {a + b}")
    return a + b

def show_scope():
    local_message = "This is a local variable."
    print(local_message)
    print("Global operation count:", operations)

while True:
    print("\n1 Fibonacci  2 Factorial  3 Recursive list sum/search  4 Functional pipeline  5 Scope/demo  0 Exit")
    choice = input("Choice: ").strip()
    if choice == "0":
        break
    try:
        if choice == "1":
            n = int(input("n (0-15): "))
            if not 0 <= n <= 15: raise ValueError("Choose n from 0 to 15.")
            print([fib(i) for i in range(n)])
        elif choice == "2":
            n = int(input("Non-negative integer: "))
            if n < 0 or n > 900: raise ValueError("Enter a value from 0 to 900.")
            print("Factorial:", factorial(n))
        elif choice == "3":
            values = [int(x) for x in input("Enter sorted integers separated by spaces: ").split()]
            print("Recursive sum:", recursive_sum(values))
            target = int(input("Value to search for: "))
            print("Index:", recursive_binary_search(values, target))
        elif choice == "4":
            values = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
            clean = list(filter(lambda x: x >= 0, values))
            evens = list(filter(lambda x: x % 2 == 0, clean))
            transformed = list(map(lambda x: round((x * 0.90) ** 2, 2), evens))
            print("Non-negative:", clean, "\nEven values:", evens,
                  "\nDiscounted then squared:", transformed)
        elif choice == "5":
            a = int(input("First number: "))
            b = int(input("Second number: "))
            tracked_add(a, b, label="Keyword-argument demo")
            tracked_add(a)  # default argument demo
            show_scope()
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Input error:", error)
