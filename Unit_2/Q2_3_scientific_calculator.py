# Name: MANISH KUMAR PRADHAN | Roll No: RU-25-10776 | Unit: 2 | Question: 2.3
"""Fault-Tolerant Scientific Calculator & Logger."""

import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate(operation, value, second=None):
    if operation == "add": return value + second
    if operation == "subtract": return value - second
    if operation == "multiply": return value * second
    if operation == "divide": return value / second
    if operation == "power": return value ** second
    if operation == "sqrt":
        if value < 0: raise NegativeSqrtError("Square root input cannot be negative.")
        return math.sqrt(value)
    if operation == "log":
        if value <= 0: raise ValueError("Logarithm input must be positive.")
        return math.log(value)
    if operation == "sin": return math.sin(math.radians(value))
    if operation == "cos": return math.cos(math.radians(value))
    if operation == "tan": return math.tan(math.radians(value))
    raise ValueError("Unknown operation.")

print("Scientific Calculator (angles are in degrees)")
while True:
    op = input("\nOperation (add/subtract/multiply/divide/power/sqrt/log/sin/cos/tan/quit): ").lower().strip()
    if op == "quit": break
    status = "FAILED"
    try:
        a = float(input("First value: "))
        b = float(input("Second value: ")) if op in {"add", "subtract", "multiply", "divide", "power"} else None
        result = calculate(op, a, b)
        print("Result:", result)
        history.append((op, a, b, result))
        status = "SUCCESS"
    except ZeroDivisionError:
        print("Error: division by zero is not allowed.")
    except NegativeSqrtError as error:
        print("Custom error:", error)
    except (ValueError, OverflowError) as error:
        print("Calculation error:", error)
    except Exception as error:
        print("Unexpected error:", error)
    else:
        print("Calculation stored in history.")
    finally:
        print("Audit status:", status)

print("\nValid calculation history:")
for item in history:
    print(item)
