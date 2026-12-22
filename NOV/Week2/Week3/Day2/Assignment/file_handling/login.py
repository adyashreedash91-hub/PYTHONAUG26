## **Question 12: User Login System**

# 1. Take username, email and password from the user.
# 2. Store the information in `account_details.txt` for this classroom exercise.
# 3. Ask the user to enter their login credentials.
# 4. Read the saved credentials.
# 5. Check whether the entered credentials match.
# 6. Display Login Successful or Invalid Credentials.




print("===== USER REGISTRATION =====")

username = input("Enter Username: ")
email = input("Enter Email: ")
password = input("Enter Password: ")

file = open("account_details.txt", "w")

file.write(username + "\n")
file.write(email + "\n")
file.write(password + "\n")

file.close()

print("\nRegistration Successful!")


print("\n===== USER LOGIN =====")

login_username = input("Enter Username: ")
login_email = input("Enter Email: ")
login_password = input("Enter Password: ")


file = open("account_details.txt", "r")

saved_username = file.readline().strip()
saved_email = file.readline().strip()
saved_password = file.readline().strip()

file.close()


if (login_username == saved_username and
    login_email == saved_email and
    login_password == saved_password):

    print("\nLogin Successful!")
else:
    print("\nInvalid Credentials!")
