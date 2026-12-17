# Name: JYOTI SETHI | Roll No: RU-25-10631 | Unit: 4 | Question: 4.3
# NumPy Numerical Sales Matrix Analyzer
import numpy as np

np.random.seed(42)
stores = ["Store A", "Store B", "Store C", "Store D"]

# 1D array of 120 random values -> (30, 4) matrix and (3, 10, 4) view
flat = np.random.randint(100, 1000, size=120).astype(float)
flat[[5, 47, 90]] = -1                       # inject invalid values
data = flat.reshape(30, 4)
weekly = data.reshape(3, 10, 4)
print("Shape:", data.shape, "| Weekly view shape:", weekly.shape)

# Replace invalid values (-1) with column medians of the valid values
masked = np.ma.masked_less(data, 0)
medians = np.ma.median(masked, axis=0)
clean = np.where(data < 0, medians, data)
print("Column medians used for replacement:", medians)
print("Invalid cells replaced:", int((data < 0).sum()))

print("\n--- Row-wise (per day) ---")
print("Sum of first 5 days :", clean.sum(axis=1)[:5])
print("Mean of first 5 days:", clean.mean(axis=1)[:5].round(2))
print("Best store on first 5 days (argmax):", clean.argmax(axis=1)[:5])

print("\n--- Column-wise (per store) ---")
print("Sum :", clean.sum(axis=0))
print("Mean:", clean.mean(axis=0).round(2))
print("Std :", clean.std(axis=0).round(2))
print("Best day per store (argmax):", clean.argmax(axis=0))

# Slicing
clean_weekly = clean.reshape(3, 10, 4)
print("\nBlock 2, Store C values:", clean_weekly[1, :, 2])
print("First 3 days of Store A & B:\n", clean[:3, :2])

# Boolean indexing: outliers above the 90th percentile
p90 = np.percentile(clean, 90)
outliers = clean[clean > p90]
print(f"\n90th percentile = {p90:.2f}; outliers ({outliers.size}):", outliers)

# Broadcasting
share = clean / clean.sum(axis=1, keepdims=True) * 100       # % share per day
with_tax = clean * 1.18                                      # +18% tax
print("\nPercentage share on Day 1:", share[0].round(2))
print("Day 1 with 18% tax       :", with_tax[0].round(2))
normalized = (clean - clean.mean(axis=0)) / clean.std(axis=0)
print("Normalized (z-score) Day 1:", normalized[0].round(2))
