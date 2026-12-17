# Name: MANISH KUMAR PRADHAN | Roll No: RU-25-10776 | Unit: 1 | Question: 1.3
"""Immutable Student Gradebook Analytics using nested tuples."""

def grade(percentage):
    if percentage >= 90: return "A"
    if percentage >= 75: return "B"
    if percentage >= 60: return "C"
    if percentage >= 40: return "D"
    return "F"

students = []
n = int(input("Enter number of students: "))
if n <= 0:
    raise ValueError("Number of students must be positive.")

for _ in range(n):
    roll = input("\nRoll number: ").strip()
    name = input("Student name: ").strip()
    marks = tuple(float(input(f"Marks in subject {i + 1} (0-100): ")) for i in range(4))
    if any(mark < 0 or mark > 100 for mark in marks):
        raise ValueError("Marks must be between 0 and 100.")
    students.append((roll, name, marks))

# Store the records as a tuple of tuples (immutable structure).
gradebook = tuple(students)
results = []
subject_totals = [0.0] * 4
passed_all = 0

print("\n--- STUDENT RESULTS ---")
for roll, name, marks in gradebook:
    total = sum(marks)
    percentage = total / 4
    letter = grade(percentage)
    results.append((name, percentage, total, letter))
    for index, mark in enumerate(marks):
        subject_totals[index] += mark
    if all(mark >= 40 for mark in marks):
        passed_all += 1
    print(f"{roll:>8} | {name:<18} | Total: {total:6.1f}/400 | "
          f"Percentage: {percentage:5.1f}% | Grade: {letter}")

ranked = tuple(sorted(results, key=lambda item: item[1], reverse=True))
topper = max(results, key=lambda item: item[1])
lowest = min(results, key=lambda item: item[1])
print("\nClass topper:", topper[0], f"({topper[1]:.1f}%)")
print("Lowest scorer:", lowest[0], f"({lowest[1]:.1f}%)")
print("Subject-wise averages:", [round(total / n, 2) for total in subject_totals])
print("Students passing all subjects:", passed_all)
print("Ranked tuple (name, percentage, total, grade):")
print(tuple(ranked))
