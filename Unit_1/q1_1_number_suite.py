# Name: Aditya Kumar Thakur | Roll No: 10102 | Unit: 1 | Question: 1.1
# Menu-Driven Number Theory & Pattern Suite

def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def armstrong(n):
    digits = str(n)
    return n == sum(int(d) ** len(digits) for d in digits)

def palindrome(n):
    return str(n) == str(n)[::-1]

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i) + " ".join(str(j) for j in range(1, i + 1)))

def read_int(prompt):
    while True:
        try:
            return int(input(prompt))          # explicit type casting + validation
        except ValueError:
            print("Invalid number, try again.")

while True:
    print("\n1. Prime factors & prime check\n2. Armstrong & Palindrome\n"
          "3. GCD / LCM\n4. Number pyramid\n5. Future option\n6. Exit")
    choice = input("Enter choice: ")
    if choice not in {"1", "2", "3", "4", "5", "6"}:
        print("Invalid choice!")
        continue                                # re-prompt
    if choice == "1":
        n = read_int("Enter number: ")
        print("Prime factors:", prime_factors(n) if n > 1 else "N/A")
        print("Prime" if is_prime(n) else "Not prime")
    elif choice == "2":
        n = read_int("Enter number: ")
        print("Armstrong" if armstrong(n) else "Not Armstrong")
        print("Palindrome" if palindrome(n) else "Not Palindrome")
    elif choice == "3":
        a, b = read_int("First number: "), read_int("Second number: ")
        g = gcd(a, b)
        print("GCD =", g, "| LCM =", (a * b) // g if g else 0)
    elif choice == "4":
        pyramid(read_int("Rows: "))
    elif choice == "5":
        pass                                    # placeholder for future option
    else:
        print("Goodbye!")
        break
