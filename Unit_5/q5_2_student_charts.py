# Name: Aditya Kumar Thakur | Roll No: 10102 | Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

np.random.seed(7)
subjects = ["Maths", "Physics", "Chemistry", "English", "CS"]
df = pd.DataFrame(np.random.randint(30, 100, (25, 5)), columns=subjects)
df.insert(0, "Student", [f"S{i + 1}" for i in range(25)])
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

def grade(p):
    return "A" if p >= 90 else "B" if p >= 75 else "C" if p >= 60 else "D" if p >= 40 else "F"

df["Grade"] = df["Percentage"].apply(grade)
avg = df[subjects].mean()
print(df.head(), "\nSubject averages:\n", avg.round(2))

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(subjects, avg, color=["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"],
              label="Average marks")
ax.bar_label(bars, fmt="%.1f")
ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Marks")
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.savefig("bar_chart.png", dpi=300, bbox_inches="tight")

# (b) Pie chart
counts = df["Grade"].value_counts()
explode = [0.1 if i == 0 else 0 for i in range(len(counts))]  # explode top slice
fig, ax = plt.subplots(figsize=(6, 6))
ax.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode, shadow=True, startangle=90)
ax.set_title("Grade Distribution")
ax.legend(counts.index, title="Grade", loc="best")
fig.savefig("pie_chart.png", dpi=300, bbox_inches="tight")

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="teal", edgecolor="black", label="Students")
ax.set(title="Distribution of Overall Percentages", xlabel="Percentage", ylabel="Number of students")
ax.grid(alpha=0.3)
ax.legend()
fig.savefig("histogram.png", dpi=300, bbox_inches="tight")
print("Saved bar_chart.png, pie_chart.png, histogram.png")
