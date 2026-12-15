import numpy as np

students = np.array([
    "Arun", "Priya", "Ravi", "Divya", "Kumar",
    "Meena", "Ajay", "Nisha", "Vijay", "Kavya"
])

marks = np.array([
    85, 92, 45, 78, 95, 32, 67, 88, 55, 76
])

print("STUDENT PERFORMANCE REPORT")
print("--------------------------")

print("Total Students:", len(students))
print("Total Marks:", np.sum(marks))
print("Average Marks:", np.mean(marks))
print("Highest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))

topper = np.argmax(marks)
print("Topper Name:", students[topper])
print("Topper Marks:", marks[topper])

print("\nPassed Students:")
print(students[marks >= 50])

print("\nFailed Students:")
print(students[marks < 50])

print("\nStudents Scoring Above 80:")
print(students[marks > 80])

print("\nSorted Marks:")
print(np.sort(marks))

print("\nGrade Analysis:")
grades = np.where(marks >= 90, "A",
         np.where(marks >= 75, "B",
         np.where(marks >= 50, "C", "F")))

for i in range(len(students)):
    print(students[i], marks[i], grades[i])
