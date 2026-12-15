
import numpy as np

days = np.array([
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday"
])

temperature = np.array([30, 32, 29, 35, 38, 34, 31])

print("WEATHER TEMPERATURE ANALYSIS")
print("----------------------------")

print("Total Days:", len(days))
print("Average Temperature:", np.mean(temperature))
print("Highest Temperature:", np.max(temperature))
print("Lowest Temperature:", np.min(temperature))

highest = np.argmax(temperature)
lowest = np.argmin(temperature)

print("Hottest Day:", days[highest])
print("Coldest Day:", days[lowest])

print("\nDays with Temperature Above 33:")
print(days[temperature > 33])

print("\nDays with Temperature Below 30:")
print(days[temperature < 30])

print("\nDays with Temperature Between 30 and 35:")
print(days[(temperature >= 30) & (temperature <= 35)])

print("\nSorted Temperatures:")
print(np.sort(temperature))

print("\nDAILY WEATHER REPORT")
for i in range(len(days)):
    if temperature[i] >= 35:
        status = "Hot"
    elif temperature[i] >= 30:
        status = "Moderate"
    else:
        status = "Cool"

    print(days[i], temperature[i], "°C", status)
