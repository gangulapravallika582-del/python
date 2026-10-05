# class Bank:
#     def __init__(self, account_holder, balance):
#         self.account_holder = account_holder
#         self.balance = balance
#     def deposit(self, amount):
#         self.balance = self.balance + amount
#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance = self.balance - amount
#         else:
#             print("Insufficient balance")
#     def __str__(self):
#         return f"Account Holder: {self.account_holder}, Balance: {self.balance}"
#     def __add__(self, other):
#         return self.balance + other.balance
#     def __sub__(self, other):
#         return self.balance - other.balance
#     def __eq__(self, other):
#         return self.balance == other.balance
#     def __lt__(self, other):
#         return self.balance < other.balance
#     def __getattribute__(self, name):
#         print("Attribute accessed:", name)
#         return object.__getattribute__(self, name)
#     def __setattr__(self, name, value):
#         if name == "balance" and value < 0:
#             print("Negative balance is not allowed")
#         else:
#             object.__setattr__(self, name, value)
# a1 = Bank("Pravi", 5000)
# a2 = Bank("Ravi", 3000)
# print(a1)
# a1.deposit(1000)
# print(a1)
# a1.withdraw(2000)
# print(a1)
# print("Addition:", a1 + a2)
# print("Subtraction:", a1 - a2)
# print("Equal:", a1 == a2)
# print("A1 has lower balance:", a1 < a2)
# a1.balance = -500

# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks
#     def grade(self):
#         if self.marks >= 90:
#             return "A"
#         elif self.marks >= 75:
#             return "B"
#         elif self.marks >= 60:
#             return "C"
#         elif self.marks >= 40:
#             return "D"
#         else:
#             return "F"
#     def __str__(self):
#         return self.name + " " + str(self.marks) + " " + self.grade()
#     def __add__(self, other):
#         return self.marks + other.marks
#     def __truediv__(self, number):
#         return self.marks / number
#     def __ge__(self, other):
#         return self.marks >= other.marks
#     def __lt__(self, other):
#         return self.marks < other.marks
#     def __getattribute__(self, name):
#         print("Accessing:", name)
#         return object.__getattribute__(self, name)
#     def __setattr__(self, name, value):
#         if name == "marks" and (value < 0 or value > 100):
#             print("Marks should be between 0 and 100")
#         else:
#             object.__setattr__(self, name, value)
# s1 = Student("Pravallika", 85)
# s2 = Student("Ravi", 70)
# print(s1)
# print(s2)
# print("Total:", s1 + s2)
# print("Division:", s1 / 2)
# print("s1 greater or equal:", s1 >= s2)
# print("s1 less:", s1 < s2)
# s1.marks = 120


# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
#     def annual_salary(self):
#         return self.salary * 12
#     def __str__(self):
#         return self.name + " " + str(self.salary)
#     def __add__(self, other):
#         return self.salary + other.salary
#     def __mul__(self, months):
#         return self.salary * months
#     def __ne__(self, other):
#         return self.salary != other.salary
#     def __le__(self, other):
#         return self.salary <= other.salary
#     def __getattribute__(self, name):
#         print("Accessing:", name)
#         return object.__getattribute__(self, name)
#     def __setattr__(self, name, value):
#         if name == "salary" and value < 10000:
#             print("Salary cannot be below 10000")
#         else:
#             object.__setattr__(self, name, value)
# e1 = Employee("Pravallika", 20000)
# e2 = Employee("Ravi", 15000)
# print(e1)
# print(e2)
# print( e1.annual_salary())
# print( e1 + e2)
# print( e1 * 6)
# print( e1 != e2)
# print( e1 <= e2)
# e1.salary = 5000


# Create a class CartItem with
# class CartItem:
#     def __init__(self, item_name, price, quantity):
#         self.item_name = item_name
#         self.price = price
#         self.quantity = quantity
#     def final_amount(self):
#         return self.price * self.quantity
#     def __str__(self):
#         return self.item_name + " " + str(self.price) + " " + str(self.quantity)
#     def __add__(self, other):
#         return self.final_amount() + other.final_amount()
#     def __mod__(self, discount):
#         return self.final_amount() % discount
#     def __lt__(self, other):
#         return self.final_amount() < other.final_amount()
#     def __ge__(self, other):
#         return self.quantity >= other.quantity
#     def __getattribute__(self, name):
#         print("Accessing:", name)
#         return object.__getattribute__(self, name)
#     def __setattr__(self, name, value):
#         if name == "quantity" and value < 1:
#             print("Quantity must be at least 1")
#         else:
#             object.__setattr__(self, name, value)
# c1 = CartItem("Pen", 20, 3)
# c2 = CartItem("Book", 100, 2)
# print(c1)
# print(c2)
# print(c1.final_amount())
# print( c2.final_amount())
# print(c1 + c2)
# print( c1 % 10)
# print(c1 < c2)
# print(c1 >= c2)
# c1.quantity = 0

# class Player:
#     def __init__(self, name, health, attack_power):
#         self.name = name
#         self.health = health
#         self.attack_power = attack_power
#     def attack(self, enemy):
#         enemy.health = enemy.health - self.attack_power
#     def __str__(self):
#         return self.name + " Health: " + str(self.health) + \
#                " Attack: " + str(self.attack_power)
#     def __add__(self, other):
#         return self.attack_power + other.attack_power
#     def __sub__(self, damage):
#         return self.health - damage
#     def __gt__(self, other):
#         return self.health > other.health
#     def __eq__(self, other):
#         return self.attack_power == other.attack_power
#     def __getattr__(self, name):
#         return "Player stat '" + name + "' is not available"
#     def __setattr__(self, name, value):
#         if name == "health" and value < 0:
#             value = 0
#         object.__setattr__(self, name, value)
# p1 = Player("Pravi", 100, 30)
# p2 = Player("Ravi", 80, 20)
# print(p1)
# print(p2)
# p1.attack(p2)
# print( p2)
# print( p1 + p2)
# print(p2 - 10)
# print( p1 > p2)
# print(p1 == p2)
# print(p1.mana)
# p2.health = -50
# print(p2)

# instance method
# class BankAccount:
#   def __init__(self, owner, balance=0):
#       self.owner       = owner
#       self.balance     = balance
#       self.transactions = []
#   def deposit(self, amount):
#       self.balance += amount
#       self.transactions.append(('deposit', amount))
#       return self.balance
#
#   def withdraw(self,amount):
#       if amount > self.balance:
#            raise ValueError('Insufficient funds')
#       self.balance -= amount
#       self.transactions.append(('withdraw', amount))
#       return self.balance
#
#   def get_summary(self):
#       return f'{self.owner}: Rs.{self.balance}'
# acc = BankAccount('Alice', 1000)
# acc.deposit(500)
# acc.withdraw(200)
# print(acc.get_summary())
#

# class Car:
#     fuel_type = "Petrol"
#
#     def __init__(self, make, model, year, price):
#         self.make = make
#         self.model = model
#         self.year = year
#         self.price = price
# car1 = Car("Toyota", "Camry", 2022, 250000)
# car2 = Car("Honda", "City", 2023, 150000)
# print("Car 1:")
# print("Make:", car1.make)
# print("Model:", car1.model)
# print("Year:", car1.year)
# print("Price:", car1.price)
# print("Fuel Type:", Car.fuel_type)

# new__init
# class Traced:
#     def __new__(cls):
#         print("__new__ called")
#         return super().__new__(cls)
#
#     def __init__(self):
#         print("__init__ called")
# print("Creating object 1:")
# obj1 = Traced()
# print("Creating object 2:")
# obj2 = Traced()

# total employ
# class Employee:
#     employee_count = 0
#
#     def __init__(self, name):
#         self.name = name
#         Employee.employee_count += 1
# e1 = Employee("Ravi")
# e2 = Employee("Sita")
# e3 = Employee("Kiran")
# print("Total Employees:", Employee.employee_count)



