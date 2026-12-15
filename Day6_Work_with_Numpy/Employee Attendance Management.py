
import numpy as np

employees = np.array([
    "Arun", "Priya", "Ravi", "Divya", "Kumar",
    "Meena", "Ajay", "Nisha", "Vijay", "Kavya"
])

attendance = np.array([25, 28, 20, 30, 26, 18, 24, 29, 15, 27])

total_days = 30

print("EMPLOYEE ATTENDANCE REPORT")
print("--------------------------")

print("Total Employees:", len(employees))
print("Working Days:", total_days)
print("Total Attendance:", np.sum(attendance))
print("Average Attendance:", np.mean(attendance))

print("\nEmployees Present:")
print(employees[attendance >= 20])

print("\nEmployees with Low Attendance:")
print(employees[attendance < 20])

percentage = (attendance / total_days) * 100

print("\nATTENDANCE PERCENTAGE")
for i in range(len(employees)):
    print(employees[i], ":", percentage[i], "%")

print("\nEmployees with 90% or Above Attendance:")
print(employees[percentage >= 90])

print("\nEmployees Below 75% Attendance:")
print(employees[percentage < 75])
