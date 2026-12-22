## **Question 11: Electricity Bill Calculation**

# 1. Create a file named `electricity_units.txt`.
# 2. Write electricity consumption units for 10 households.
# 3. Read all units from the file.
# 4. Calculate the total units consumed.
# 5. Find the highest and lowest consumption.
# 6. Display the average consumption.



file = open("electricity_units.txt", "w")

print("Enter electricity units for 10 households:")

for i in range(10):
    units = int(input("Enter units for household " + str(i + 1) + ": "))
    file.write(str(units) + "\n")

file.close()

print("\nElectricity units saved successfully!")

file = open("electricity_units.txt", "r")

units_list = []

for line in file:
    units = int(line.strip())
    units_list.append(units)

file.close()


total = sum(units_list)
highest = max(units_list)
lowest = min(units_list)
average = total / len(units_list)


print("\n===== ELECTRICITY CONSUMPTION REPORT =====")
print("Total Units Consumed:", total)
print("Highest Consumption:", highest)
print("Lowest Consumption:", lowest)
print("Average Consumption:", average)
