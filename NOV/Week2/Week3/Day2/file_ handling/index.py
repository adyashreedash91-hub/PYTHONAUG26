# print("Hello from file handling")
# file = open("student.txt","x")
# file.close()
# print("students file created..")


# open file
# file = open("student.txt","r")
# print("file opened")
# file.closed


# read file
# file = open("student.txt","r")
# info = file.read()
# print(info)
# file.close


# read first line
# file = open("student.txt","r")
# info = file.readline()
# print(info)
# file.close


# read each line
# file = open("student.txt","r")
# info = file.readlines()
# print(info)
# file.close

#add text in multiple lines
# file = open("student.txt","w")
# file.write("This is new line for student 4 \n")
# file.write("This is new line for student 5 \n")
# file.write("This is new line for student 6 \n")
# file.write("This is new line for student 7 \n")
# file.close()
# print("New text added in student file")

# students = ["student1 \n", "student2 \n", "student3 \n"]
# file = open("students.txt","w")
# file.writelines(students)
# file.close()
# print("New text added in student file")

#  students = ["student1 \n", "student2 \n", "student3 \n"]
# file = open("students.txt","w")
# file.writelines(students)
# file.close()
# print("New text added in student file")

# import os 
# os.remove("students.txt","student-renamed.txt")
# print("renamed succesfully")

# import os 
# os.remove("students.txt","student-renamed.txt")
# print("delete succesfully")

# import os 
# file = os.path.exists("student.txt")
# if file:
#     print("file exists")
# else:
#     print("No exist")

# import os 
# size = os.path.getsize("student.txt")
# print(size)

# import os
# os.makedirs("student")
# print("Directory created")

# import csv
# with open ("student.csv","w", newline="")as file:
#     wr = csv.writer(file)

#     wr.writerow(["Name","Age","Address"])
#     wr.writerow(["st1",11,"bbsr"])
#     wr.writerow(["st2",22,"bbsr1"])


# import csv
# with open ("student.csv")





# import json

# student = {
#     "name":"student 1",
#     "age":22,
#     "city":"bbsr"
# }
# with open("student.json","w")as file:
#     json.dump(student,file,indent=4)


# import json 
# with open("student.json","r")as file:
#      data = json.load(file)
# print(data['name'])

