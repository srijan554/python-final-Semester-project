# Unit 1 - Question 1.3: Student Gradebook using Tuples
students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print("\nStudent", i + 1)
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j+1}: ")) for j in range(4))
    students.append((roll, name, marks))

students = tuple(students)  # Nested tuple
results = []
subject_totals = [0] * 4
passed_all = 0

for roll, name, marks in students:  # Tuple unpacking
    total = sum(marks)
    percentage = total / 4
    if percentage >= 80:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 40:
        grade = "C"
    else:
        grade = "F"

    if all(mark >= 33 for mark in marks):
        passed_all += 1
    for j in range(4):
        subject_totals[j] += marks[j]
    results.append((name, total, percentage, grade))

print("\n--- RESULTS ---")
for name, total, percentage, grade in results:
    print(f"{name}: Total={total}, Percentage={percentage:.2f}%, Grade={grade}")

print("Topper:", max(results, key=lambda x: x[2])[0])
print("Lowest scorer:", min(results, key=lambda x: x[2])[0])
print("Subject averages:", tuple(round(x / n, 2) for x in subject_totals))
print("Students passing all subjects:", passed_all)
print("Ranked names:", tuple(x[0] for x in sorted(results, key=lambda x: x[2], reverse=True)))
