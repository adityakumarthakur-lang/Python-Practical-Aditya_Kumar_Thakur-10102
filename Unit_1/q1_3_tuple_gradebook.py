# Name: Aditya Kumar Thakur | Roll No: 10102 | Unit: 1 | Question: 1.3
# Immutable Student Gradebook Analytics

n = int(input("Number of students: "))
students = []
for _ in range(n):
    roll = int(input("Roll no: "))
    name = input("Name: ")
    marks = tuple(float(input(f"  Marks in subject {i + 1} (out of 100): ")) for i in range(4))
    students.append((roll, name, marks))
students = tuple(students)                      # tuple of tuples

def grade(p):
    return "A" if p >= 90 else "B" if p >= 75 else "C" if p >= 60 else "D" if p >= 40 else "F"

results = []
print(f"\n{'Roll':<6}{'Name':<12}{'Total':>8}{'Percent':>10}{'Grade':>7}")
for roll, name, (m1, m2, m3, m4) in students:   # tuple unpacking
    total = m1 + m2 + m3 + m4
    pct = total / 4
    g = grade(pct)
    results.append((roll, name, total, pct, g))
    print(f"{roll:<6}{name:<12}{total:>8.1f}{pct:>9.2f}%{g:>7}")

topper = max(results, key=lambda r: r[3])
lowest = min(results, key=lambda r: r[3])
print(f"\nTopper : {topper[1]} ({topper[3]:.2f}%)")
print(f"Lowest : {lowest[1]} ({lowest[3]:.2f}%)")

print("Subject-wise averages:")
for i in range(4):
    avg = sum(s[2][i] for s in students) / n
    print(f"  Subject {i + 1}: {avg:.2f}")

passed_all = sum(1 for s in students if all(m >= 40 for m in s[2]))
print("Students passing all subjects:", passed_all)

ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
print("Rank list:", ranked)
