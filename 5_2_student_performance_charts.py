# Unit 5 - Question 5.2: Student Performance Charts using Pandas and Matplotlib
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student{i}" for i in range(1, 21)],
    "Python": [78,85,67,90,56,72,88,91,63,75,82,69,94,58,77,86,71,80,65,89],
    "Java": [80,79,70,92,60,75,84,88,66,73,85,72,91,62,79,87,74,82,68,90],
    "DBMS": [82,88,65,85,59,78,90,93,61,76,80,70,95,57,81,89,73,84,66,92],
    "Maths": [75,82,69,87,55,71,86,90,64,78,83,68,92,60,76,85,72,81,67,88],
    "English": [80,84,72,89,62,76,88,91,68,79,85,74,94,63,82,87,75,83,70,90]
}
df = pd.DataFrame(data)
subjects = ["Python", "Java", "DBMS", "Maths", "English"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def grade(p):
    if p >= 80:
        return "A"
    elif p >= 70:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
print("Subject averages:")
print(df[subjects].mean())
print("\nStudent results:")
print(df[["Name", "Total", "Percentage", "Grade"]])

# 1. Bar chart: average marks in each subject
averages = df[subjects].mean()
plt.figure(figsize=(8, 5))
bars = plt.bar(subjects, averages)
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.grid(axis="y")
for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
             f"{bar.get_height():.1f}", ha="center", va="bottom")
plt.tight_layout()
plt.savefig("subject_average.png", dpi=300)
plt.show()

# 2. Pie chart: grade distribution
grade_counts = df["Grade"].value_counts()
plt.figure(figsize=(6, 6))
plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
        explode=[0.1] + [0] * (len(grade_counts)-1))
plt.title("Grade Distribution")
plt.savefig("grade_distribution.png", dpi=300)
plt.show()

# 3. Histogram: percentage distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black")
plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y")
plt.savefig("percentage_histogram.png", dpi=300)
plt.show()

print("Saved three chart images as PNG files.")
