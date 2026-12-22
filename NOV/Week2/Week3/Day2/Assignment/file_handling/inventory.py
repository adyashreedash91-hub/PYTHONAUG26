## **Question 9: Product Inventory (CSV)**

# 1. Create a CSV file named `inventory.csv`.
# 2. Add product ID, product name, category, price and quantity.
# 3. Add details of at least five products.
# 4. Read the CSV file using a loop.
# 5. Display all product details.

import csv

file = open("inventory.csv", "w", newline="")

writer = csv.writer(file)


writer.writerow(["Product ID", "Product Name", "Category", "Price", "Quantity"])


products = [
    [101, "Laptop", "Electronics", 50000, 10],
    [102, "Mobile", "Electronics", 20000, 15],
    [103, "Keyboard", "Accessories", 800, 20],
    [104, "Mouse", "Accessories", 500, 25],
    [105, "Printer", "Electronics", 12000, 8]
]

writer.writerows(products)

file.close()

print("Inventory CSV file created successfully!")


file = open("inventory.csv", "r")

reader = csv.reader(file)

print("\n===== PRODUCT INVENTORY =====")


for row in reader:
    print(row)

file.close()
