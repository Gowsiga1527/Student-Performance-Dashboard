
import numpy as np

products = np.array([
    "Laptop", "Mouse", "Keyboard", "Monitor", "Printer",
    "Laptop", "Mouse", "Speaker", "Monitor", "Keyboard"
])

stock = np.array([15, 50, 30, 10, 8, 12, 40, 25, 5, 20])

print("PRODUCT STOCK ANALYSIS")
print("----------------------")

print("Total Products:", len(products))
print("Total Stock:", np.sum(stock))
print("Average Stock:", np.mean(stock))
print("Maximum Stock:", np.max(stock))
print("Minimum Stock:", np.min(stock))

print("\nAvailable Products:")
print(products[stock > 0])

print("\nLow Stock Products (Below 15):")
print(products[stock < 15])

print("\nProducts with Stock Above 30:")
print(products[stock > 30])

print("\nUnique Product Names:")
print(np.unique(products))

print("\nSorted Stock:")
print(np.sort(stock))

print("\nPRODUCT DETAILS")
for i in range(len(products)):
    if stock[i] < 15:
        status = "Low Stock"
    else:
        status = "Available"

    print(products[i], stock[i], status)
