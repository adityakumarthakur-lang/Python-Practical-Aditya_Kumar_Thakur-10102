# Name: Aditya Kumar Thakur | Roll No: 10102 | Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator
import random
from collections import Counter
from datetime import datetime

# 1. Generate sample log (write mode)
levels = ["INFO", "WARNING", "ERROR"]
messages = ["User login successful", "Disk usage high", "Database connection failed",
            "Request processed", "Cache cleared", "Timeout while calling API",
            "File uploaded", "Service started", "Memory usage warning", "Payment failed"]
random.seed(1)
with open("server.log", "w") as f:
    for i in range(25):
        ts = f"2026-12-18 10:{i:02d}:{random.randint(0, 59):02d}"
        f.write(f"{ts} {random.choice(levels)} {random.choice(messages)}\n")

# 2. Parse (read mode)
lines = words = chars = 0
severity = Counter()
word_counter = Counter()
with open("server.log", "r") as f:
    for line in f:
        lines += 1
        chars += len(line)
        parts = line.split()
        words += len(parts)
        severity[parts[2]] += 1
        word_counter.update(w.lower() for w in parts[3:])

top5 = word_counter.most_common(5)

# 3. Report (write mode)
with open("report.txt", "w") as r:
    r.write("===== LOG ANALYSIS REPORT =====\n")
    r.write(f"Total lines     : {lines}\nTotal words     : {words}\nTotal characters: {chars}\n\n")
    r.write("Severity counts:\n")
    for lvl in levels:
        r.write(f"  {lvl:<8}: {severity[lvl]}\n")
    r.write("\nTop 5 words:\n")
    for w, c in top5:
        r.write(f"  {w:<12}: {c}\n")

# 4. Audit (append mode)
with open("audit.txt", "a") as a:
    a.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print(open("report.txt").read())
