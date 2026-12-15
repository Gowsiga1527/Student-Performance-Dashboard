import numpy as np


def header(title):
    print("\n" + title)
    print("-" * len(title))


# 1. College Student Result Analysis
def student_result_analysis():
    students = np.array(["Arun", "Priya", "Ravi", "Divya", "Kumar",
                         "Meena", "Ajay", "Nisha", "Vijay", "Kavya"])
    marks = np.array([85, 92, 45, 78, 95, 32, 67, 88, 55, 76])

    header("STUDENT PERFORMANCE REPORT")
    print("Total Students:", len(students))
    print("Total Marks:", np.sum(marks))
    print("Average Marks:", np.mean(marks))
    print("Highest Marks:", np.max(marks))
    print("Lowest Marks:", np.min(marks))

    topper = np.argmax(marks)
    print("Topper Name:", students[topper])
    print("Topper Marks:", marks[topper])

    print("\nPassed Students:", students[marks >= 50])
    print("Failed Students:", students[marks < 50])
    print("Students Scoring Above 80:", students[marks > 80])
    print("Sorted Marks:", np.sort(marks))

    print("\nGrade Analysis:")
    grades = np.where(marks >= 90, "A",
             np.where(marks >= 75, "B",
             np.where(marks >= 50, "C", "F")))
    for i in range(len(students)):
        print(students[i], marks[i], grades[i])


# 2. Employee Attendance Management
def attendance_management():
    employees = np.array(["Arun", "Priya", "Ravi", "Divya", "Kumar",
                          "Meena", "Ajay", "Nisha"])
    present = np.array([26, 24, 18, 22, 15, 25, 20, 26])
    working_days = 26

    percentage = (present / working_days) * 100

    header("EMPLOYEE ATTENDANCE REPORT")
    print("Working Days:", working_days)
    print("Average Attendance: %.2f%%" % np.mean(percentage))

    print("\nFull Attendance:", employees[present == working_days])
    print("Attendance Shortage (< 75%):", employees[percentage < 75])
    print("Good Attendance (>= 90%):", employees[percentage >= 90])

    print("\nDetails:")
    for i in range(len(employees)):
        status = "Eligible" if percentage[i] >= 75 else "Shortage"
        print("%-8s Present: %2d  %.1f%%  %s" %
              (employees[i], present[i], percentage[i], status))

    print("\nMost Regular:", employees[np.argmax(present)])
    print("Least Regular:", employees[np.argmin(present)])


# 3. Monthly Business Sales Report
def monthly_sales_report():
    months = np.array(["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                       "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
    sales = np.array([120000, 135000, 128000, 150000, 162000, 158000,
                      170000, 175000, 168000, 190000, 210000, 235000])

    header("MONTHLY SALES REPORT")
    print("Total Sales:", np.sum(sales))
    print("Average Monthly Sales: %.2f" % np.mean(sales))
    print("Best Month:", months[np.argmax(sales)], np.max(sales))
    print("Worst Month:", months[np.argmin(sales)], np.min(sales))

    diff = np.diff(sales)
    print("\nMonth-to-Month Change:")
    for i in range(len(diff)):
        trend = "UP" if diff[i] > 0 else "DOWN"
        print("%s -> %s : %7d  %s" % (months[i], months[i + 1], diff[i], trend))

    print("\nBiggest Growth:", months[np.argmax(diff) + 1], np.max(diff))
    print("Months Above Average:", months[sales > np.mean(sales)])

    growth = ((sales[-1] - sales[0]) / sales[0]) * 100
    print("Year Growth (Jan to Dec): %.2f%%" % growth)


# 4. Employee Salary & Bonus Calculator
def salary_bonus_calculator():
    employees = np.array(["Arun", "Priya", "Ravi", "Divya", "Kumar", "Meena"])
    salary = np.array([30000, 45000, 28000, 60000, 35000, 52000])
    rating = np.array([5, 4, 2, 5, 3, 4])

    bonus_percent = np.where(rating == 5, 20,
                    np.where(rating == 4, 15,
                    np.where(rating == 3, 10, 5)))
    bonus = salary * bonus_percent / 100
    gross = salary + bonus
    tax = np.where(gross > 50000, gross * 0.10, gross * 0.05)
    net = gross - tax

    header("SALARY & BONUS REPORT")
    for i in range(len(employees)):
        print("%-6s Salary: %6d  Bonus: %7.0f  Tax: %6.0f  Net: %8.0f" %
              (employees[i], salary[i], bonus[i], tax[i], net[i]))

    print("\nTotal Salary Expense:", np.sum(salary))
    print("Total Bonus Paid:", np.sum(bonus))
    print("Average Net Pay: %.2f" % np.mean(net))
    print("Highest Paid:", employees[np.argmax(net)])
    print("Lowest Paid:", employees[np.argmin(net)])

    raised = salary * 1.10
    print("\nSalary after 10% Hike:", raised)


# 5. Product Stock Analysis
def product_stock_analysis():
    products = np.array(["Pen", "Book", "Bag", "Pencil", "Marker",
                         "Notebook", "Eraser", "Folder"])
    category = np.array(["Stationery", "Books", "Bags", "Stationery",
                         "Stationery", "Books", "Stationery", "Office"])
    stock = np.array([120, 45, 10, 200, 8, 60, 150, 25])

    header("PRODUCT STOCK REPORT")
    print("Total Stock:", np.sum(stock))
    print("Average Stock: %.2f" % np.mean(stock))

    order = np.argsort(stock)
    print("\nProducts sorted by stock (low to high):")
    for i in order:
        print("%-9s %d" % (products[i], stock[i]))

    print("\nLow Stock (< 30):", products[stock < 30])
    print("Highest Stock:", products[np.argmax(stock)])

    cats, counts = np.unique(category, return_counts=True)
    print("\nUnique Categories:", cats)
    for c, n in zip(cats, counts):
        total = np.sum(stock[category == c])
        print("%-11s Products: %d  Total Stock: %d" % (c, n, total))


# 6. Customer Purchase Analysis
def customer_purchase_analysis():
    customers = np.array(["Arun", "Priya", "Arun", "Ravi", "Priya", "Divya",
                          "Arun", "Ravi", "Kumar", "Priya"])
    amount = np.array([1200, 800, 450, 2300, 1500, 600, 900, 700, 3000, 400])

    header("CUSTOMER PURCHASE REPORT")
    print("Total Purchases:", len(amount))
    print("Total Revenue:", np.sum(amount))
    print("Mean:", np.mean(amount))
    print("Median:", np.median(amount))
    print("Std Deviation: %.2f" % np.std(amount))
    print("Highest Purchase:", np.max(amount), "by", customers[np.argmax(amount)])

    print("\nPurchases above 1000:", amount[amount > 1000])
    print("Customers with purchase above 1000:", np.unique(customers[amount > 1000]))

    print("\nCustomer-wise Total:")
    unique_customers = np.unique(customers)
    totals = np.array([np.sum(amount[customers == c]) for c in unique_customers])
    for c, t in zip(unique_customers, totals):
        print("%-6s %d" % (c, t))

    print("\nBest Customer:", unique_customers[np.argmax(totals)])


# 7. Hospital Patient Data Analysis
def hospital_patient_analysis():
    patients = np.array(["P01", "P02", "P03", "P04", "P05",
                         "P06", "P07", "P08", "P09", "P10"])
    age = np.array([25, 67, 45, 72, 8, 33, 59, 81, 14, 40])
    temp = np.array([98.6, 101.2, 99.1, 102.5, 100.4, 98.2, 103.0, 99.8, 101.0, 98.9])
    pulse = np.array([72, 95, 80, 110, 100, 70, 118, 88, 98, 76])

    header("HOSPITAL PATIENT REPORT")
    print("Total Patients:", len(patients))
    print("Average Age: %.1f" % np.mean(age))
    print("Average Temperature: %.2f F" % np.mean(temp))
    print("Oldest Patient:", patients[np.argmax(age)], np.max(age))
    print("Youngest Patient:", patients[np.argmin(age)], np.min(age))

    print("\nFever Patients (> 100 F):", patients[temp > 100])
    print("Senior Citizens (>= 60):", patients[age >= 60])
    print("Children (< 15):", patients[age < 15])

    critical = (temp > 102) | (pulse > 110)
    print("Critical Patients:", patients[critical])

    print("\nAge Group Count:")
    print("  Child  (<18)  :", np.sum(age < 18))
    print("  Adult  (18-59):", np.sum((age >= 18) & (age < 60)))
    print("  Senior (60+)  :", np.sum(age >= 60))


# 8. Exam Result Management
def exam_result_management():
    students = np.array(["Arun", "Priya", "Ravi", "Divya", "Kumar", "Meena"])
    subjects = ["Tamil", "English", "Maths", "Science", "Social"]
    marks = np.array([
        [78, 82, 90, 85, 88],
        [92, 95, 98, 94, 96],
        [40, 35, 50, 42, 45],
        [65, 70, 60, 72, 68],
        [30, 45, 38, 50, 42],
        [85, 80, 75, 88, 90],
    ])

    total = np.sum(marks, axis=1)
    average = np.mean(marks, axis=1)
    passed = np.all(marks >= 40, axis=1)
    grades = np.where(average >= 90, "O",
             np.where(average >= 80, "A",
             np.where(average >= 70, "B",
             np.where(average >= 60, "C",
             np.where(average >= 40, "D", "F")))))

    header("EXAM RESULT SHEET")
    for i in range(len(students)):
        result = "PASS" if passed[i] else "FAIL"
        print("%-6s Total: %3d  Avg: %5.1f  Grade: %s  %s" %
              (students[i], total[i], average[i], grades[i], result))

    print("\nPass Count:", np.sum(passed))
    print("Fail Count:", np.sum(~passed))
    print("Pass Percentage: %.1f%%" % (np.sum(passed) / len(students) * 100))

    print("\nRank List:")
    rank_order = np.argsort(-total)
    for rank, i in enumerate(rank_order, start=1):
        print(rank, students[i], total[i])

    print("\nSubject-wise Average:")
    for s, a in zip(subjects, np.mean(marks, axis=0)):
        print("%-8s %.2f" % (s, a))
    print("Subject-wise Highest:", dict(zip(subjects, np.max(marks, axis=0))))


# 9. Weather Temperature Analysis
def weather_analysis():
    days = np.array(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
    temp = np.array([32.5, 34.0, 35.2, 33.8, 31.0, 29.5, 30.2])

    header("WEEKLY WEATHER REPORT (Celsius)")
    print("Average Temperature: %.2f" % np.mean(temp))
    print("Highest Temperature:", np.max(temp), "on", days[np.argmax(temp)])
    print("Lowest Temperature:", np.min(temp), "on", days[np.argmin(temp)])
    print("Temperature Range:", np.max(temp) - np.min(temp))

    print("\nHot Days (> 33):", days[temp > 33])
    print("Cool Days (< 31):", days[temp < 31])

    print("\nDay-to-Day Change:", np.round(np.diff(temp), 1))
    print("Fahrenheit Values:", np.round(temp * 9 / 5 + 32, 1))

    feel = np.where(temp >= 34, "Very Hot",
           np.where(temp >= 31, "Warm", "Pleasant"))
    for d, t, f in zip(days, temp, feel):
        print(d, t, f)


# 10. Real Estate Price Analysis
def real_estate_analysis():
    houses = np.array(["H1", "H2", "H3", "H4", "H5", "H6", "H7", "H8"])
    price = np.array([4500000, 6200000, 3800000, 8500000,
                      5100000, 7200000, 3200000, 9500000])
    area = np.array([1200, 1500, 1000, 2000, 1300, 1700, 900, 2300])

    per_sqft = price / area

    header("REAL ESTATE PRICE REPORT")
    print("Average Price: %.2f" % np.mean(price))
    print("Median Price:", np.median(price))
    print("Std Deviation: %.2f" % np.std(price))
    print("Variance: %.2f" % np.var(price))
    print("Costliest:", houses[np.argmax(price)], np.max(price))
    print("Cheapest:", houses[np.argmin(price)], np.min(price))

    print("\n25th Percentile:", np.percentile(price, 25))
    print("75th Percentile:", np.percentile(price, 75))

    print("\nPrice per Sq.ft:")
    for h, p in zip(houses, per_sqft):
        print("%s  %.2f" % (h, p))

    print("\nHouses Above Average Price:", houses[price > np.mean(price)])
    print("Best Value (lowest price/sqft):", houses[np.argmin(per_sqft)])

    corr = np.corrcoef(area, price)[0, 1]
    print("Correlation (Area vs Price): %.3f" % corr)


# Menu
projects = {
    1: ("College Student Result Analysis", student_result_analysis),
    2: ("Employee Attendance Management", attendance_management),
    3: ("Monthly Business Sales Report", monthly_sales_report),
    4: ("Employee Salary & Bonus Calculator", salary_bonus_calculator),
    5: ("Product Stock Analysis", product_stock_analysis),
    6: ("Customer Purchase Analysis", customer_purchase_analysis),
    7: ("Hospital Patient Data Analysis", hospital_patient_analysis),
    8: ("Exam Result Management", exam_result_management),
    9: ("Weather Temperature Analysis", weather_analysis),
    10: ("Real Estate Price Analysis", real_estate_analysis),
}

if __name__ == "__main__":
    while True:
        print("\n===== NUMPY MINI PROJECTS =====")
        for no, (name, _) in projects.items():
            print("%2d. %s" % (no, name))
        print(" 0. Exit")

        try:
            choice = int(input("Enter project number: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 0:
            print("Goodbye!")
            break
        elif choice in projects:
            projects[choice][1]()
        else:
            print("Invalid choice. Try again.")
