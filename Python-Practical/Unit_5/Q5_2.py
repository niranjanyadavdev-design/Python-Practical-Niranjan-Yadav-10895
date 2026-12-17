# Name: Niranjan Yadav
# Roll No: RU-25-10895
# Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student{i}" for i in range(1, 21)],
    "Python": [78, 85, 92, 67, 73, 88, 95, 61, 70, 82, 90, 56, 77, 84, 69, 93, 64,    
               81, 75, 87],
    "Java":   [72, 80, 89, 65, 76, 91, 94, 58, 74, 83, 88, 60, 79, 86, 68, 96, 63,
               82, 77, 85],
    "Math":   [80, 75, 94, 62, 70, 86, 97, 55, 73, 88, 91, 59, 78, 82, 66, 95, 61,
               84, 76, 89],
    "English":[74, 82, 90, 68, 72, 85, 93, 60, 76, 80, 87, 57, 75, 88, 65, 92, 62,
               83, 79, 86],
    "Science":[79, 84, 96, 63, 75, 89, 98, 59, 71, 86, 92, 58, 80, 85, 67, 94, 65,
               87, 74, 90]
}

df = pd.DataFrame(data)
subjects = ["Python", "Java", "Math", "English", "Science"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def grade(value):
    if value >= 90:
        return "A"
    if value >= 80:
        return "B"
    if value >= 70:
        return "C"
    if value >= 60:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
print("Subject averages:\n", df[subjects].mean())
print("\nStudent results:\n", df[["Name", "Total", "Percentage", "Grade"]])
print("\nGrade distribution:\n", df["Grade"].value_counts())

# 1. Grouped bar chart: subject average marks
averages = df[subjects].mean()
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(subjects, averages, label="Average marks")
ax.bar_label(bars, fmt="%.1f")
ax.set_title("Average Marks per Subject")
ax.set_ylabel("Average Marks")
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("subject_average_bar.png", dpi=300)
plt.close(fig)

# 2. Pie chart: grade distribution, explode the largest slice
grade_counts = df["Grade"].value_counts().sort_index()
explode = [0.1 if value == grade_counts.max() else 0 for value in grade_counts]
fig, ax = plt.subplots(figsize=(7, 6))
ax.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
       explode=explode, startangle=90)
ax.set_title("Grade Distribution")
ax.legend(title="Grades")
fig.tight_layout()
fig.savefig("grade_distribution_pie.png", dpi=300)
plt.close(fig)

# 3. Histogram: overall percentage distribution
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv("student_performance.csv", index=False)
print("\nSaved 3 chart PNG files and student_performance.csv")
