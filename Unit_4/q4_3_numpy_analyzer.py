# Name: Aditya Kumar Thakur | Roll No: 10102 | Unit: 4 | Question: 4.3
# NumPy Numerical Sales Matrix Analyzer
import numpy as np

np.random.seed(42)
data = np.random.randint(100, 1000, 120).astype(float)     # 1D array of 120 values
data[[5, 37, 80]] = -1                                       # invalid values
m = data.reshape(30, 4)                                      # 30 days x 4 stores
weekly = m[:30].reshape(3, 10, 4)                            # (3, 10, 4) view
print("Shape:", m.shape, "| Weekly view:", weekly.shape)

# Replace invalid values with masked medians (per store)
masked = np.ma.masked_less(m, 0)
medians = np.ma.median(masked, axis=0).data
for j in range(4):
    m[m[:, j] < 0, j] = medians[j]

print("\nColumn-wise (per store) sum :", m.sum(axis=0))
print("Column-wise mean            :", m.mean(axis=0).round(2))
print("Column-wise std             :", m.std(axis=0).round(2))
print("Best day per store (argmax) :", m.argmax(axis=0))
print("Row-wise (per day) sum, first 5:", m.sum(axis=1)[:5])

print("\nDays 1-7, store 2 (slice):", m[0:7, 1])
print("Block 2, first 3 days, all stores:\n", weekly[1, :3, :])

p90 = np.percentile(m, 90)
outliers = m[m > p90]
print(f"\n90th percentile = {p90:.2f} | outliers ({outliers.size}):", outliers)

share = m / m.sum(axis=1, keepdims=True) * 100               # broadcasting
print("\nPercentage share, day 1:", share[0].round(2))
with_tax = m * 1.18                                          # 18% tax broadcast
print("Day 1 with 18% tax     :", with_tax[0].round(2))
