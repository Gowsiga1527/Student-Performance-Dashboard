
import numpy as np

patients = np.array([
    "Patient1", "Patient2", "Patient3", "Patient4",
    "Patient5", "Patient6", "Patient7", "Patient8",
    "Patient9", "Patient10"
])

ages = np.array([25, 45, 60, 35, 70, 55, 22, 80, 40, 65])

temperature = np.array([
    98.6, 101.2, 99.0, 102.5, 98.4,
    100.5, 98.2, 103.0, 99.5, 101.0
])

print("HOSPITAL PATIENT DATA ANALYSIS")
print("-----------------------------")

print("Total Patients:", len(patients))
print("Average Patient Age:", np.mean(ages))
print("Maximum Age:", np.max(ages))
print("Minimum Age:", np.min(ages))

print("Average Temperature:", np.mean(temperature))
print("Highest Temperature:", np.max(temperature))
print("Lowest Temperature:", np.min(temperature))

print("\nPatients with High Temperature (Above 100):")
print(patients[temperature > 100])

print("\nPatients with Normal Temperature:")
print(patients[temperature <= 100])

print("\nPatients Above 60 Years:")
print(patients[ages > 60])

print("\nPATIENT DETAILS")
for i in range(len(patients)):
    if temperature[i] > 100:
        status = "High Temperature"
    else:
        status = "Normal Temperature"

    print(patients[i], "Age:", ages[i],
          "Temperature:", temperature[i], status)
