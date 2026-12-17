# Name: Niranjan Yadav
# Roll No: RU-25-10895
# Unit: 1 | Question: 1.3
# Immutable Student Gradebook Analytics

students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Subject {j + 1} marks: ")) for j in range(4))
    students.append((roll, name, marks))

students = tuple(students)  # nested tuple

results = []
for roll, name, marks in students:  # tuple unpacking
    total = sum(marks)
    percentage = total / 4
    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"
    results.append((roll, name, marks, total, percentage, grade))

print("\n----- STUDENT RESULTS -----")
for roll, name, marks, total, percentage, grade in results:
    print(f"{roll} | {name} | Marks: {marks} | Total: {total:.1f} "
          f"| Percentage: {percentage:.2f}% | Grade: {grade}")

topper = max(results, key=lambda item: item[4])
lowest = min(results, key=lambda item: item[4])
print("\nClass topper:", topper[1], f"({topper[4]:.2f}%)")
print("Lowest scorer:", lowest[1], f"({lowest[4]:.2f}%)")

print("\nSubject-wise averages:")
for subject_index in range(4):
    average = sum(student[2][subject_index] for student in students) / n
    print(f"Subject {subject_index + 1}: {average:.2f}")

passing = sum(all(mark >= 40 for mark in student[2]) for student in students)
print("Students passing all subjects:", passing)

ranking = sorted(results, key=lambda item: item[4], reverse=True)
ranked_names = tuple(item[1] for item in ranking)
print("\nRanking:")
for position, item in enumerate(ranking, start=1):
    print(f"{position}. {item[1]} - {item[4]:.2f}%")
print("Ranked tuple:", ranked_names)
