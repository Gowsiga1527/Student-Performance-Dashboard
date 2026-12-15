
import numpy as np

employees = np.array([
    "Arun", "Priya", "Ravi", "Divya", "Kumar",
    "Meena", "Ajay", "Nisha", "Vijay", "Kavya"
])

salary = np.array([
    25000, 30000, 22000, 40000, 35000,
    28000, 32000, 45000, 26000, 38000
])

print("EMPLOYEE SALARY AND BONUS REPORT")
print("--------------------------------")

print("Total Employees:", len(employees))
print("Total Salary:", np.sum(salary))
print("Average Salary:", np.mean(salary))

bonus = np.where(salary >= 35000,
                 salary * 0.15,
                 salary * 0.10)

total_salary = salary + bonus

print("\nSALARY DETAILS")

for i in range(len(employees)):
    print("\nEmployee:", employees[i])
    print("Basic Salary:", salary[i])
    print("Bonus:", bonus[i])
    print("Total Salary:", total_salary[i])

print("\nEmployees with Salary Above 30000:")
print(employees[salary > 30000])

print("\nEmployees with Salary Below 30000:")
print(employees[salary < 30000])

print("\nTotal Bonus Paid:", np.sum(bonus))
print("Total Salary After Bonus:", np.sum(total_salary))
