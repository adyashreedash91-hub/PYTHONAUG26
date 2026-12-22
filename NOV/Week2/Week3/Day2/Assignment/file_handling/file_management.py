## **Question 7: File Management Menu**

# Create a menu-driven program with these options:

# 1. Create a file named `company_profile.txt`.
# 2. Write company information.
# 3. Read file content.
# 4. Append new company details.
# 5. Rename the file to `business_profile.txt`.
# 6. Delete the file.
# 7. Exit.

import os

while True:
    print("\n===== COMPANY FILE MANAGEMENT =====")
    print("1. Create File")
    print("2. Write Company Information")
    print("3. Read File Content")
    print("4. Append Company Details")
    print("5. Rename File")
    print("6. Delete File")
    print("7. Exit")

    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        file = open("company_profile.txt", "w")
        file.close()
        print("File created successfully!")

    elif choice == 2:
        file = open("company_profile.txt", "w")

        name = input("Enter Company Name: ")
        location = input("Enter Company Location: ")
        employees = input("Enter Number of Employees: ")

        file.write("Company Name: " + name + "\n")
        file.write("Location: " + location + "\n")
        file.write("Employees: " + employees + "\n")

        file.close()
        print("Company information written successfully!")

    elif choice == 3:
        if os.path.exists("company_profile.txt"):
            file = open("company_profile.txt", "r")
            print("\nCompany Information:")
            print(file.read())
            file.close()
        elif os.path.exists("business_profile.txt"):
            file = open("business_profile.txt", "r")
            print("\nCompany Information:")
            print(file.read())
            file.close()
        else:
            print("File does not exist!")

    elif choice == 4:
        if os.path.exists("company_profile.txt"):
            file = open("company_profile.txt", "a")
            details = input("Enter New Company Details: ")
            file.write(details + "\n")
            file.close()
            print("Details appended successfully!")
        else:
            print("Company file does not exist!")

    elif choice == 5:
        if os.path.exists("company_profile.txt"):
            os.rename("company_profile.txt", "business_profile.txt")
            print("File renamed successfully!")
        else:
            print("Company file does not exist!")

    elif choice == 6:
        if os.path.exists("business_profile.txt"):
            os.remove("business_profile.txt")
            print("File deleted successfully!")
        elif os.path.exists("company_profile.txt"):
            os.remove("company_profile.txt")
            print("File deleted successfully!")
        else:
            print("File does not exist!")

    elif choice == 7:
        print("Thank you! Program exited.")
        break

    else:
        print("Invalid choice! Please enter 1 to 7.")
