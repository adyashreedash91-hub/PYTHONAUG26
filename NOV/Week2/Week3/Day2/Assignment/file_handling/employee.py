# Question 2: Employee Records
# 1. Create a file named employee_records.txt.
# 2. Take details of 5 employees using a loop.
# 3. Collect employee ID, name, department and monthly salary.
# 4. Write each employee's details into the file.
# 5. Read and display all employee records.

file = open("employee_records.txt", "w")

for i in range(5):
    print("\nEnter Details of Employee", i + 1)

    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    department = input("Enter Department: ")
    salary = input("Enter Monthly Salary: ")

    file.write("Employee ID: " + emp_id + "\n")
    file.write("Employee Name: " + name + "\n")
    file.write("Department: " + department + "\n")
    file.write("Monthly Salary: " + salary + "\n")
    file.write("-------------------------\n")

file.close()

print("\nAll employee records saved successfully!")


file = open("employee_records.txt", "r")

print("\nAll Employee Records:")
print(file.read())

file.close()
