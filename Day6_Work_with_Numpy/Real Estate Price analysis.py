
import numpy as np

locations = np.array([
    "Chennai", "Coimbatore", "Madurai", "Salem",
    "Trichy", "Erode", "Chennai", "Salem",
    "Madurai", "Coimbatore"
])

prices = np.array([
    7500000, 4500000, 3500000, 3000000,
    4000000, 2800000, 8500000, 3200000,
    3800000, 5000000
])

print("REAL ESTATE PRICE ANALYSIS")
print("--------------------------")

print("Total Properties:", len(locations))
print("Total Property Value:", np.sum(prices))
print("Average Property Price:", np.mean(prices))
print("Median Property Price:", np.median(prices))
print("Highest Property Price:", np.max(prices))
print("Lowest Property Price:", np.min(prices))

highest = np.argmax(prices)
lowest = np.argmin(prices)

print("Most Expensive Location:", locations[highest])
print("Least Expensive Location:", locations[lowest])

print("\nProperties Above 50 Lakhs:")
print(locations[prices > 5000000])

print("\nProperties Below 40 Lakhs:")
print(locations[prices < 4000000])

print("\nSorted Property Prices:")
print(np.sort(prices))

print("\nPROPERTY DETAILS")
for i in range(len(locations)):
    if prices[i] >= 5000000:
        category = "High Price"
    elif prices[i] >= 3500000:
        category = "Medium Price"
    else:
        category = "Low Price"

    print(locations[i], "Price:", prices[i], category)
