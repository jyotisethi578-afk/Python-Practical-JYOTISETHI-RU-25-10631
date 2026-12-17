# Name: JYOTI SETHI  | Roll No: RU-25-10631  | Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

np.random.seed(3)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
n = 24
df = pd.DataFrame(np.random.randint(35, 100, size=(n, 5)), columns=subjects)
df.insert(0, "Student", [f"S{i:02d}" for i in range(1, n + 1)])
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5


def grade(p):
    return "A" if p >= 85 else "B" if p >= 70 else "C" if p >= 60 else "D" if p >= 50 else "F"


df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()
print(df.head(10).to_string(index=False))
print("\nSubject averages:\n", averages.round(2))
print("\nGrade distribution:\n", grade_counts)

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"]
bars = ax.bar(subjects, averages, color=colors, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks per Subject")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.savefig("bar_chart.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# (b) Pie chart with exploded top slice
fig, ax = plt.subplots(figsize=(6, 6))
explode = [0.1 if g == grade_counts.idxmax() else 0 for g in grade_counts.index]
ax.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%", explode=explode,
       shadow=True, startangle=90)
ax.set_title("Grade Distribution")
ax.legend(title="Grade", loc="upper left", bbox_to_anchor=(1, 1))
fig.savefig("pie_chart.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#4C72B0", edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(alpha=0.4)
ax.legend()
fig.savefig("histogram.png", dpi=300, bbox_inches="tight")
plt.close(fig)
print("\nSaved bar_chart.png, pie_chart.png, histogram.png")
