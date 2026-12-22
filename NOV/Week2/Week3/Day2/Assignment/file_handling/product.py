## **Question 5: Search for a Product**

# 1. Create a file named `product_catalog.txt`.
# 2. Add at least 10 product names.
# 3. Ask the user to enter a product name.
# 4. Check whether the product exists in the file.
# 5. Display how many times the product appears.

file = open("product_catalog.txt", "w")

products = [
    "Laptop",
    "Mobile",
    "Keyboard",
    "Mouse",
    "Monitor",
    "Laptop",
    "Headphones",
    "Charger",
    "Mouse",
    "Printer"
]

for item in products:
    file.write(item + "\n")

file.close()

print("Product catalog created successfully!")


search_product = input("\nEnter Product Name to Search: ")


file = open("product_catalog.txt", "r")

content = file.read()


count = content.lower().splitlines().count(search_product.lower())

if count > 0:
    print("\nProduct Found!")
    print("Product Name:", search_product)
    print("Number of times found:", count)
else:
    print("\nProduct Not Found!")

file.close()
