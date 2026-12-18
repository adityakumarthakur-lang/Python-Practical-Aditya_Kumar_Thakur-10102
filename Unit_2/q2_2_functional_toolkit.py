# Name: Aditya Kumar Thakur | Roll No: 10102 | Unit: 2 | Question: 2.2
# Functional Data Pipeline & Recursive Toolkit

ops_count = 0                                   # global scope tracker

def track():
    global ops_count
    ops_count += 1

def fib(n):
    track()
    return n if n < 2 else fib(n - 1) + fib(n - 2)

def fact(n):
    track()
    return 1 if n <= 1 else n * fact(n - 1)

def list_sum(lst):
    track()
    return 0 if not lst else lst[0] + list_sum(lst[1:])

def binary_search(lst, target, low=0, high=None):
    track()
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)

def greet(name, greeting="Hello", punct="!"):   # default arguments
    track()
    return f"{greeting}, {name}{punct}"

def scope_demo():
    x = "local"                                 # local scope
    print("Inside function x =", x)

def get_list():
    return [int(v) for v in input("Enter numbers separated by space: ").split()]

while True:
    print("\n1. Recursion\n2. Arguments & Scope\n3. Lambda/Map/Filter pipeline\n4. Exit")
    ch = input("Choice: ")
    if ch == "1":
        n = int(input("n: "))
        print("Fibonacci:", [fib(i) for i in range(n)])
        print("Factorial:", fact(n))
        lst = get_list()
        print("Recursive sum:", list_sum(lst))
        t = int(input("Search value (in sorted list): "))
        print("Binary search index:", binary_search(sorted(lst), t))
    elif ch == "2":
        print(greet("Asha"))
        print(greet("Ravi", greeting="Namaste"))
        print(greet(punct="?", name="Sam"))     # keyword arguments
        x = "global"
        scope_demo()
        print("Outside function x =", x)
        print("Total operations so far:", ops_count)
    elif ch == "3":
        data = get_list()
        cleaned = list(filter(lambda v: v >= 0, data))
        evens = list(filter(lambda v: v % 2 == 0, cleaned))
        squared = list(map(lambda v: v ** 2, evens))
        discounted = list(map(lambda v: round(v * 0.9, 2), cleaned))
        print("Cleaned (no negatives):", cleaned)
        print("Evens:", evens)
        print("Squared evens:", squared)
        print("10% discounted:", discounted)
    elif ch == "4":
        print("Total operations executed:", ops_count)
        break
    else:
        print("Invalid choice")
