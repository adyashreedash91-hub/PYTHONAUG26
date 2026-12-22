## **Question 6: Copy Notes**

# 1. Create a file named `python_notes.txt`.
# 2. Write some Python programming notes.
# 3. Read the complete content.
# 4. Create another file named `backup_notes.txt`.
# 5. Copy all content from the original file into the backup file.
# 6. Display a success message.

file = open("python_notes.txt", "w")

notes = """Python is a high-level programming language.
Python is easy to learn and understand.
Python supports Object Oriented Programming.
Python uses variables to store data.
Python supports loops and functions.
Python is used in AI, Machine Learning and Web Development."""

file.write(notes)
file.close()


file = open("python_notes.txt", "r")

content = file.read()

print("Original Python Notes:")
print(content)

file.close()


backup = open("backup_notes.txt", "w")

backup.write(content)

backup.close()

print("\nNotes copied successfully!")
