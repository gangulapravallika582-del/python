# Student Class – Instance Method
# class Student:
#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         self.marks = marks
#
#     def display_details(self):
#         print("Name:", self.name)
#         print("Age:", self.age)
#         print("Marks:", self.marks)
#
#
# s1 = Student("Ravi", 20, 85)
# s1.display_details()

# BankAccount – Deposit Amount
# class BankAccount:
#     def __init__(self, account_holder, balance):
#         self.account_holder = account_holder
#         self.balance = balance
#
#     def deposit(self, amount):
#         self.balance = self.balance + amount
#         print("Updated Balance:", self.balance)
#
#
# a1 = BankAccount("Ravi", 5000)
# a1.deposit(2000)

# Employee – Increment Salary
# class Employee:
#     def __init__(self, emp_id, name, salary):
#         self.emp_id = emp_id
#         self.name = name
#         self.salary = salary
#
#     def increment_salary(self, amount):
#         self.salary = self.salary + amount
#         print("Updated Salary:", self.salary)
#
#
# e1 = Employee(101, "Ravi", 30000)
# e1.increment_salary(5000)

# Employee – Change Company
# class Employee:
#     company = "Infosys"
#
#     @classmethod
#     def change_company(cls, new_company):
#         cls.company = new_company
#
#
# print("Old Company:", Employee.company)
#
# Employee.change_company("TCS")
#
# print("New Company:", Employee.company)

# Bank – Change Bank Name
# class Bank:
#     bank_name = "SBI"
#
#     @classmethod
#     def change_bank(cls, new_bank):
#         cls.bank_name = new_bank
#
#
# print("Old Bank:", Bank.bank_name)
#
# Bank.change_bank("HDFC")
#
# print("New Bank:", Bank.bank_name)

# Hospital – Change Hospital Name
# class Hospital:
#     hospital_name = "City Hospital"
#
#     @classmethod
#     def change_hospital(cls, new_name):
#         cls.hospital_name = new_name
#
#
# print("Old Hospital:", Hospital.hospital_name)
#
# Hospital.change_hospital("Apollo Hospital")
#
# print("New Hospital:", Hospital.hospital_name)

# Voting – Static Method
# class Voting:
#
#     @staticmethod
#     def is_eligible(age):
#         if age >= 18:
#             print("Eligible to Vote")
#         else:
#             print("Not Eligible")
#
#
# Voting.is_eligible(15)

# MovieTicket – Ticket Price
# class MovieTicket:
#
#     @staticmethod
#     def ticket_price(age):
#         if age < 12:
#             return 100
#         elif age <= 60:
#             return 200
#         else:
#             return 150
#
#
# price = MovieTicket.ticket_price(25)
# print("Ticket Price:", price)

# class MovieTicket:
#
#     @staticmethod
#     def ticket_price(age):
#         if age < 12:
#             return 100
#         if age <= 60:
#             return 200
#         return 150
#
#
# age = 65
# price = MovieTicket.ticket_price(age)
#
# print("Age:", age)
# print("Ticket Price:", price)

# DeliveryService – Delivery Charge
# class DeliveryService:
#
#     @staticmethod
#     def delivery_charge(amount):
#         if amount >= 500:
#             return 0
#         else:
#             return 50
#
#
# charge = DeliveryService.delivery_charge(400)
# print("Delivery Charge:", charge)

# class DeliveryService:
#
#     @staticmethod
#     def delivery_charge(amount):
#         if amount >= 500:
#             return 0
#         return 50
#
#
# amount = 400
#
# charge = DeliveryService.delivery_charge(amount)
#
# print("Amount:", amount)
# print("Delivery Charge:", charge)