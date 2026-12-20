# Name: Aditya Raj | Roll No: RU-25-10109 | Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")                      # save files without needing a display
import matplotlib.pyplot as plt

SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer"]
rng = np.random.default_rng(7)
df = pd.DataFrame(rng.integers(35, 100, size=(24, 5)), columns=SUBJECTS)
df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, 25)])

df["Total"] = df[SUBJECTS].sum(axis=1)
df["Percentage"] = df["Total"] / (len(SUBJECTS) * 100) * 100


def grade(p):
    return "A" if p >= 85 else "B" if p >= 70 else "C" if p >= 60 else "D" if p >= 50 else "F"


df["Grade"] = df["Percentage"].apply(grade)
avg = df[SUBJECTS].mean()
print(df.round(2).head(10))
print("\nSubject averages:\n", avg.round(2))
print("\nGrade counts:\n", df["Grade"].value_counts())

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
colors = ["#e74c3c", "#3498db", "#2ecc71", "#f39c12", "#9b59b6"]
bars = ax.bar(avg.index, avg.values, color=colors, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Average Marks", ylim=(0, 100))
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.savefig("bar_chart.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# (b) Pie chart with exploded top slice
counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()
explode = [0.12 if g == counts.idxmax() else 0 for g in counts.index]
fig, ax = plt.subplots(figsize=(6, 6))
ax.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode, shadow=True, startangle=90,
       colors=plt.cm.Set2.colors[:len(counts)])
ax.set_title("Grade Distribution")
ax.legend(title="Grade", loc="lower right")
fig.savefig("pie_chart.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#1abc9c", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set(title="Distribution of Overall Percentages", xlabel="Percentage", ylabel="Number of Students")
ax.grid(alpha=0.4)
ax.legend()
fig.savefig("histogram.png", dpi=300, bbox_inches="tight")
plt.close(fig)

print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")
