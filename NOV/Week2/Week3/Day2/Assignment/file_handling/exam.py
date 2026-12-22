## **Question 8: Examination Result**

# 1. Create a file named `exam_result.txt`.
# 2. Take student name, roll number and marks in five subjects.
# 3. Calculate total marks and percentage.
# 4. Check whether the student passed or failed.
# 5. Write the complete result into the file.
# 6. Read and display the result.

name = input("Enter Student Name: ")
roll = input("Enter Roll Number: ")


marks = []

for i in range(5):
    mark = int(input("Enter marks in subject " + str(i + 1) + ": "))
    marks.append(mark)


total = sum(marks)
percentage = total / 5

# Checking pass or fail
if all(mark >= 33 for mark in marks):
    result = "Pass"
else:
    result = "Fail"


file = open("exam_result.txt", "w")

file.write("Student Name: " + name + "\n")
file.write("Roll Number: " + roll + "\n")
file.write("Marks: " + str(marks) + "\n")
file.write("Total Marks: " + str(total) + "/500\n")
file.write("Percentage: " + str(percentage) + "%\n")
file.write("Result: " + result + "\n")

file.close()

print("\nResult saved successfully!")


file = open("exam_result.txt", "r")

print("\n===== EXAMINATION RESULT =====")
print(file.read())

file.close()
