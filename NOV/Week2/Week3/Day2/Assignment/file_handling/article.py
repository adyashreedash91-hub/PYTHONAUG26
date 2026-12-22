## **Question 4: Paragraph Analysis**

# 1. Create a file named `article.txt`.
# 2. Write a paragraph about technology.
# 3. Read the file.
# 4. Count the total characters.
# 5. Count the total words.
# 6. Count the total lines.



file = open("article.txt", "w")

paragraph = """Technology plays an important role in our daily life.
It makes our work easier and faster.
We use technology in education, communication, healthcare and business."""

file.write(paragraph)
file.close()

print("Paragraph written successfully!")


file = open("article.txt", "r")

content = file.read()

print("\nArticle Content:")
print(content)

characters = len(content)
words = len(content.split())
lines = len(content.splitlines())

print("\nParagraph Analysis:")
print("Total Characters:", characters)
print("Total Words:", words)
print("Total Lines:", lines)

file.close()
