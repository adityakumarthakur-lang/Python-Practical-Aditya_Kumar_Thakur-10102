# Name: Aditya Kumar Thakur | Roll No: 10102 | Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger
import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate(op, a, b=None):
    if op == "add":  return a + b
    if op == "sub":  return a - b
    if op == "mul":  return a * b
    if op == "div":  return a / b
    if op == "pow":  return math.pow(a, b)
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number")
        return math.sqrt(a)
    if op == "log":  return math.log(a)
    if op == "sin":  return math.sin(math.radians(a))
    if op == "cos":  return math.cos(math.radians(a))
    if op == "tan":  return math.tan(math.radians(a))
    raise ValueError("Unknown operation")

ONE_ARG = {"sqrt", "log", "sin", "cos", "tan"}
print("Operations: add sub mul div pow sqrt log sin cos tan | quit")

while True:
    op = input("\nOperation: ").strip().lower()
    if op == "quit":
        break
    ok = False
    try:
        a = float(input("First number: "))
        b = None if op in ONE_ARG else float(input("Second number: "))
        result = calculate(op, a, b)
    except ValueError as e:
        print("ValueError:", e)
    except ZeroDivisionError:
        print("Error: division by zero")
    except OverflowError:
        print("Error: result too large")
    except NegativeSqrtError as e:
        print("NegativeSqrtError:", e)
    else:
        print("Result =", result)
        history.append({"op": op, "a": a, "b": b, "result": result})
        ok = True
    finally:
        print(f"[Audit] Last calculation {'SUCCESS' if ok else 'FAILED'} | valid calculations so far: {len(history)}")

print("\nHistory:")
for h in history:
    print(h)
