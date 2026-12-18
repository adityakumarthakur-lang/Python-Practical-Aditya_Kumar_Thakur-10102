# Name: Aditya Kumar Thakur | Roll No: 10102 | Unit: 3 | Question: 3.2
# University Employee & Payroll System (Inheritance + Polymorphism)

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id, self.name = emp_id, name
        self.department, self.base_salary = department, base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<10}{self.department:<10}{type(self).__name__:<18}"

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=5000):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        return self.base_salary * (1 + (self.hra_pct + self.da_pct) / 100) + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours = hourly_rate, hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        return self.base_salary * (self.attendance_pct / 100)

staff = [
    FullTimeEmployee(101, "Asha", "CS", 60000),
    FullTimeEmployee(102, "Ravi", "Maths", 55000, bonus=8000),
    PartTimeEmployee(201, "Meena", "Physics", 500, 80),
    PartTimeEmployee(202, "Karan", "CS", 600, 60),
    Intern(301, "Sara", "CS", 12000, 90),
    Intern(302, "Tom", "Maths", 10000, 75),
]

print(f"{'ID':<6}{'Name':<10}{'Dept':<10}{'Type':<18}{'Salary':>12}")
total = 0
for e in staff:                                  # polymorphic call
    sal = e.calculate_salary()
    total += sal
    print(e.display_info() + f"{sal:>12,.2f}")
print("-" * 56)
print(f"{'Total monthly expenditure':<44}{total:>12,.2f}")
