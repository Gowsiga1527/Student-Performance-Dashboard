
import numpy as np

students = np.array([
    "Arun", "Priya", "Ravi", "Divya", "Kumar",
    "Meena", "Ajay", "Nisha", "Vijay", "Kavya"
])

marks = np.array([
    85, 92, 35, 78, 95, 42, 67, 88, 55, 76
])

print("EXAM RESULT MANAGEMENT")
print("----------------------")

print("Total Students:", len(students))
print("Total Marks:", np.sum(marks))
print("Average Marks:", np.mean(marks))

passed = marks >= 50
failed = marks < 50

print("Number of Passed Students:", np.sum(passed))
print("Number of Failed Students:", np.sum(failed))

print("\nPassed Students:")
print(students[passed])

print("\nFailed Students:")
print(students[failed])

grades = np.where(marks >= 90, "A+",
         np.where(marks >= 80, "A",
         np.where(marks >= 70, "B",
         np.where(marks >= 50, "C", "F"))))

print("\nEXAM RESULT DETAILS")

for i in range(len(students)):
    if marks[i] >= 50:
        result = "PASS"
    else:
        result = "FAIL"

    print(students[i], "Marks:", marks[i],
          "Grade:", grades[i], "Result:", result)

print("\nHighest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))
print("Topper:", students[np.argmax(marks)])
