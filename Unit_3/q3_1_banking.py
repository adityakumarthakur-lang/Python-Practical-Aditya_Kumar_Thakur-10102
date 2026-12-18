# Name: Aditya Kumar Thakur | Roll No: 10102 | Unit: 3 | Question: 3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, acc_no, holder, balance=0):
        self._acc_no = acc_no                   # protected
        self.holder = holder
        self.__balance = balance                # private
        self.history = []
        BankAccount.total_accounts += 1

    @property
    def acc_no(self):
        return self._acc_no

    def get_balance(self):
        return self.__balance

    def deposit(self, amt):
        if amt <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amt
        self.history.append(f"Deposited {amt}")

    def withdraw(self, amt):
        if amt <= 0:
            raise ValueError("Amount must be positive")
        if amt > self.__balance:                # overdraft protection
            raise ValueError("Insufficient funds - overdraft not allowed")
        self.__balance -= amt
        self.history.append(f"Withdrew {amt}")

    def transfer(self, other, amt):
        self.withdraw(amt)
        other.deposit(amt)
        self.history.append(f"Transferred {amt} to {other.acc_no}")

    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate_acc_no(acc_no):
        return acc_no.isdigit() and len(acc_no) == 6

accounts = {}

def find(prompt="Account number: "):
    acc = accounts.get(input(prompt))
    if acc is None:
        raise ValueError("Account not found")
    return acc

while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Balance & History 6.Set interest rate 7.Exit")
    ch = input("Choice: ")
    try:
        if ch == "1":
            no = input("New 6-digit account number: ")
            if not BankAccount.validate_acc_no(no) or no in accounts:
                raise ValueError("Invalid or duplicate account number")
            accounts[no] = BankAccount(no, input("Holder name: "), float(input("Opening balance: ")))
            print("Account created. Total accounts:", BankAccount.total_accounts)
        elif ch == "2":
            find().deposit(float(input("Amount: ")))
        elif ch == "3":
            find().withdraw(float(input("Amount: ")))
        elif ch == "4":
            src = find("From account: ")
            dst = find("To account: ")
            src.transfer(dst, float(input("Amount: ")))
        elif ch == "5":
            a = find()
            print(f"{a.holder} | Balance: {a.get_balance():.2f} | Interest rate: {BankAccount.interest_rate}%")
            print("History:", a.history)
        elif ch == "6":
            BankAccount.set_interest_rate(float(input("New rate %: ")))
        elif ch == "7":
            break
        else:
            print("Invalid choice")
    except ValueError as e:
        print("Error:", e)
