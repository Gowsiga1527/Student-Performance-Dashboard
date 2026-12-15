
import numpy as np

customers = np.array([
    "Arun", "Priya", "Ravi", "Divya", "Kumar",
    "Meena", "Ajay", "Nisha", "Vijay", "Kavya"
])

purchases = np.array([
    1500, 2500, 800, 4000, 3200,
    1200, 5000, 1800, 900, 3500
])

print("CUSTOMER PURCHASE ANALYSIS")
print("--------------------------")

print("Total Customers:", len(customers))
print("Total Purchase Amount:", np.sum(purchases))
print("Average Purchase:", np.mean(purchases))
print("Highest Purchase:", np.max(purchases))
print("Lowest Purchase:", np.min(purchases))

highest = np.argmax(purchases)
lowest = np.argmin(purchases)

print("Highest Spending Customer:", customers[highest])
print("Lowest Spending Customer:", customers[lowest])

print("\nCustomers Spending Above 3000:")
print(customers[purchases > 3000])

print("\nCustomers Spending Below 1500:")
print(customers[purchases < 1500])

print("\nVIP Customers (Purchase Above 2500):")
print(customers[purchases > 2500])

print("\nPURCHASE DETAILS")
for i in range(len(customers)):
    if purchases[i] >= 3000:
        category = "High Spending"
    elif purchases[i] >= 1500:
        category = "Medium Spending"
    else:
        category = "Low Spending"

    print(customers[i], purchases[i], category)

print("\nSorted Purchase Amounts:")
print(np.sort(purchases))
