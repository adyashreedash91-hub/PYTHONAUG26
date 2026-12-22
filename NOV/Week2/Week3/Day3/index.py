# oop
# class and object
#  class Employee:







# class Employee:

#     def __init__(self, name):
#         self.name = name
#         self.salary = 45000

#     def employee_details(self):
#         return f"Hi {self.name}, your salary is {self.salary}"



# emp1 = Employee("Rahul")
# emp2 = Employee("Rohit")
# emp3 = Employee("Raj")
# emp4 = Employee("Ram")


# print(emp1.employee_details())
# print(emp2.employee_details())
# print(emp3.employee_details())
# print(emp4.employee_details())



# class Calculator:
#     def __init__(self, a, b):
#         self.a = a
#         self.b = b
    
#     def add(self):
#         return self.a + self.b

#     def sub(self):
#         return self.a - self.b

#     def mul(self):
#         return self.a * self.b

#     def div(self):
#         return self.a / self.b

# cal = Calculator(40, 60)

# print("Addition:", cal.add())
# print("Subtraction:", cal.sub())
# print("Multiplication:", cal.mul())
# print("Division:", cal.div())




# class BankPassbook:

#     def __init__(self, name="User", balance=0):
#         self.name = name
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount
#         print("Deposit Amount:", amount)

#     def withdraw(self, amount):
#         self.balance -= amount
#         print("Withdraw Amount:", amount)

#     def show(self):
#         print("Name:", self.name)
#         print("Balance:", self.balance)


# b1 = BankPassbook("Adyashree", 5000)

# b1.deposit(1000)
# b1.withdraw(500)
# b1.show()
