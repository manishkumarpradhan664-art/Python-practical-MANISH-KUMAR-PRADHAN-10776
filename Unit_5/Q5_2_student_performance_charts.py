# Name: MANISH KUMAR PRADHAN | Roll No: RU-25-10776 | Unit: 5 | Question: 5.2
"""Multi-Chart Student Performance Report using Pandas and Matplotlib."""

import pandas as pd
import matplotlib.pyplot as plt

students = [
    ("Aarav", 78, 82, 75, 88, 80), ("Diya", 91, 89, 94, 90, 92),
    ("Kabir", 65, 70, 68, 72, 66), ("Meera", 55, 60, 58, 62, 57),
    ("Ishaan", 42, 48, 45, 50, 44), ("Anaya", 86, 84, 88, 91, 87),
    ("Rohan", 73, 76, 71, 74, 78), ("Sara", 96, 93, 95, 97, 94),
    ("Vivaan", 35, 40, 38, 42, 36), ("Aditi", 68, 72, 70, 66, 74),
    ("Arjun", 81, 79, 83, 85, 80), ("Ira", 59, 56, 61, 58, 60),
    ("Dev", 88, 90, 86, 84, 89), ("Mira", 47, 52, 49, 54, 50),
    ("Reyansh", 76, 74, 78, 80, 77), ("Tara", 92, 95, 90, 93, 91),
    ("Nikhil", 62, 65, 60, 67, 64), ("Kiara", 39, 43, 41, 45, 40),
    ("Om", 84, 81, 86, 88, 83), ("Zoya", 71, 69, 74, 76, 72),
]
columns = ["Name", "Maths", "Science", "English", "Python", "Computer"]
df = pd.DataFrame(students, columns=columns)
subjects = columns[1:]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def grade(value):
    if value >= 90: return "A"
    if value >= 75: return "B"
    if value >= 60: return "C"
    if value >= 40: return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

print("Subject averages:\n", averages.round(2))
print("\nGrade distribution:\n", grade_counts)
print("\nStudent results:\n", df[["Name", "Total", "Percentage", "Grade"]].to_string(index=False))

# (a) Grouped/colored bar chart of average marks by subject.
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(averages.index, averages.values, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks per Subject")
ax.set_ylabel("Average marks (out of 100)")
ax.set_ylim(0, 110)
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig("subject_averages.png", dpi=300)
plt.close(fig)

# (b) Pie chart with exploded top grade slice.
fig, ax = plt.subplots(figsize=(7, 6))
explode = [0.10 if count == grade_counts.max() and count > 0 else 0 for count in grade_counts]
ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
       explode=explode, startangle=90)
ax.set_title("Grade Distribution")
ax.legend(grade_counts.index, title="Grades")
fig.tight_layout()
fig.savefig("grade_distribution.png", dpi=300)
plt.close(fig)

# (c) Histogram of overall percentages.
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Overall percentage")
ax.set_ylabel("Number of students")
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig("percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv("student_performance.csv", index=False)
print("\nSaved three high-resolution PNG charts and student_performance.csv.")
