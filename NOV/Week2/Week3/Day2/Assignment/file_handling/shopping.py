## **Question 3: Shopping List**

# 1. Create a file named `shopping_list.txt`.
# 2. Add five shopping items.
# 3. Append three more items without deleting the existing content.
# 4. Read the file and display all shopping items.

file = open("shopping_list.txt", "w")

print("Enter 5 Shopping Items:")

for i in range(5):
    item = input("Enter item: ")
    file.write(item + "\n")

file.close()

print("\nFive items added successfully!")


file = open("shopping_list.txt", "a")

print("\nEnter 3 More Shopping Items:")

for i in range(3):
    item = input("Enter item: ")
    file.write(item + "\n")

file.close()

print("\nThree more items added successfully!")


file = open("shopping_list.txt", "r")

print("\nYour Shopping List:")
print(file.read())

file.close()
