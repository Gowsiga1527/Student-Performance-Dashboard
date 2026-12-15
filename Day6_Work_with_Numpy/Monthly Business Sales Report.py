
import numpy as np

months = np.array([
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
])

sales = np.array([
    25000, 30000, 28000, 35000,
    40000, 32000, 45000, 42000,
    38000, 50000, 55000, 60000
])

print("MONTHLY BUSINESS SALES REPORT")
print("-----------------------------")

print("Total Annual Sales:", np.sum(sales))
print("Average Monthly Sales:", np.mean(sales))
print("Highest Sales:", np.max(sales))
print("Lowest Sales:", np.min(sales))

highest = np.argmax(sales)
lowest = np.argmin(sales)

print("Best Sales Month:", months[highest])
print("Lowest Sales Month:", months[lowest])

print("\nMonthly Sales Details:")
for i in range(len(months)):
    print(months[i], ":", sales[i])

print("\nMonths with Sales Above 40000:")
print(months[sales > 40000])

print("\nMonths with Sales Below Average:")
print(months[sales < np.mean(sales)])

difference = sales[1:] - sales[:-1]

print("\nMonth-to-Month Sales Difference:")
for i in range(len(difference)):
    print(months[i + 1], ":", difference[i])
