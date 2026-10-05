# class Student:
#     total_students = 0
#     passing_mark = 40
#
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks
#         Student.total_students += 1
#     def result(self):
#         if self.marks >= Student.passing_mark:
#             return "Pass"
#         else:
#             return "Fail"
#     @classmethod
#     def curve_marks(cls, students, percentage):
#         for student in students:
#             increase = student.marks * percentage / 100
#             student.marks += increase
#     @staticmethod
#     def grade(marks):
#         if marks >= 90:
#             return "A"
#         elif marks >= 75:
#             return "B"
#         elif marks >= 60:
#             return "C"
#         elif marks >= 40:
#             return "D"
#         else:
#             return "F"
# s1 = Student("Ravi", 35)
# s2 = Student("Priya", 65)
# students = [s1, s2]
# print("Total Students:", Student.total_students)
# for s in students:
#     print("\nName:", s.name)
#     print("Updated Marks:", s.marks)
#     print("Result:", s.result())
#     print("Grade:", Student.grade(s.marks))
#
# class Product:
#     base_tax_rate = 0.2
#     def __init__(self, name, base_price):
#         self.name = name
#         self.base_price = base_price
#     def final_price(self):
#         if self.Check(self.base_price):
#             finalprice=self.base_price+(self.base_price*Product.base_tax_rate)
#             return finalprice
#         else:
#             return 'Invalid Price'
#     @classmethod
#     def change_tax_rate(cls, new):
#         cls.base_tax_rate = new
#     @staticmethod
#     def check_price(price):
#         return price >0 and price <100000
# p1 = Product("Laptop", 50000)
# p2 = Product("Headphones", -500)
# print(p1.final())
# print(p2.final())
# Product.change_tax(0.5)
# print(p1.final_price())
# print(p2.final_price())

# class Product:
#     tax_rate = 10
#     def __init__(self, name, base_price):
#         self.name = name
#         self.base_price = base_price
#     def final_price(self):
#         tax = self.base_price * Product.tax_rate / 100
#         return self.base_price + tax
#     @classmethod
#     def change_tax_rate(cls, new_rate):
#         cls.tax_rate = new_rate
#     @staticmethod
#     def valid_price(price):
#         if price >= 0 and price <= 100000:
#             return True
#         else:
#             return False
# p1 = Product("Laptop", 50000)
# p2 = Product("Mobile", 20000)
# p3 = Product("Headphones", -500)
#
# print("Before Changing Tax Rate")
# print(p1.name, "Final Price =", p1.final_price())
# print(p2.name, "Final Price =", p2.final_price())
# print("\nPrice Validity")
# print(p1.name, ":", Product.valid_price(p1.base_price))
# print(p2.name, ":", Product.valid_price(p2.base_price))
# print(p3.name, ":", Product.valid_price(p3.base_price))
# Product.change_tax_rate(18)
#
# print("\nAfter Changing Tax Rate")
# print(p1.name, "Final Price =", p1.final_price())
# print(p2.name, "Final Price =", p2.final_price())

# class Employee:
#     # Class variable
#     min_experience = 5
#
#     # Constructor
#     def __init__(self, name, experience, department):
#         self.name = name
#         self.experience = experience
#         self.department = department
#
#     # Instance method
#     def promotion(self):
#         if self.experience >= Employee.min_experience:
#             print(self.name, "is Eligible for Promotion")
#         else:
#             print(self.name, "is Not Eligible for Promotion")
#
#     # Class method
#     @classmethod
#     def update_criteria(cls, exp):
#         cls.min_experience = exp
#
#     # Static method
#     @staticmethod
#     def valid_department(dept):
#         departments = ["HR", "Tech", "Admin"]
#         if dept in departments:
#             return True
#         else:
#             return False
#
#
# # Creating employees
# e1 = Employee("Rahul", 6, "Tech")
# e2 = Employee("Sneha", 3, "HR")
# e3 = Employee("Ravi", 8, "Sales")
#
# print("Before Updating Promotion Criteria")
# e1.promotion()
# e2.promotion()
# e3.promotion()
#
# print("\nDepartment Validation")
# print(e1.department, Employee.valid_department(e1.department))
# print(e2.department, Employee.valid_department(e2.department))
# print(e3.department, Employee.valid_department(e3.department))
#
# # Updating promotion criteria
# Employee.update_criteria(7)
#
# print("\nAfter Updating Promotion Criteria")
# e1.promotion()
# e2.promotion()
# e3.promotion()

# class Loan:
#     # Class variable
#     interest_rate = 10
#
#     # Constructor
#     def __init__(self, name, principal):
#         self.name = name
#         self.principal = principal
#
#     # Instance method
#     def total_payable(self):
#         total = self.principal + (self.principal * Loan.interest_rate / 100)
#         print(self.name, "Total Payable =", total)
#
#     # Class method
#     @classmethod
#     def update_interest_rate(cls, rate):
#         cls.interest_rate = rate
#
#     # Static method
#     @staticmethod
#     def check_eligibility(salary):
#         if salary > 25000:
#             return True
#         else:
#             return False
#
#
# # Creating loan accounts
# l1 = Loan("Ravi", 100000)
# l2 = Loan("Priya", 50000)
#
# print("Before Interest Rate Update")
# l1.total_payable()
# l2.total_payable()
#
# print("\nLoan Eligibility")
# print("Ravi:", Loan.check_eligibility(30000))
# print("Priya:", Loan.check_eligibility(20000))
#
# # Updating interest rate
# Loan.update_interest_rate(12)
#
# print("\nAfter Interest Rate Update")
# l1.total_payable()
# l2.total_payable()


# class Course:
#     total_courses = 0
#     min_duration = 30
#     def __init__(self, title, duration, enrolled_students):
#         self.title = title
#         self.duration = duration
#         self.enrolled_students = enrolled_students
#         Course.total_courses += 1
#     def enroll_student(self):
#         self.enrolled_students += 1
#         print(self.title, "Students =", self.enrolled_students)
#     @classmethod
#     def update_min_duration(cls, duration):
#         cls.min_duration = duration
#     @staticmethod
#     def check_duration(duration):
#         if duration >= 0 and duration <= 365:
#             return True
#         else:
#             return False
# c1 = Course("Python", 45, 20)
# c2 = Course("Java", 60, 15)
#
# print("Total Courses:", Course.total_courses)
#
# print("\nEnrolling Students")
# c1.enroll_student()
# c2.enroll_student()
# Course.update_min_duration(40)
# print("\nUpdated Minimum Duration:", Course.min_duration)
# print("\nDuration Check")
# print("Python:", Course.check_duration(c1.duration))
# print("Java:", Course.check_duration(c2.duration))
# print("Invalid:", Course.check_duration(-10))


# class Vehicle:
#     service_rate = 2      # Rs.2 per km
#     def __init__(self, model, kilometers_run, service_history):
#         self.model = model
#         self.kilometers_run = kilometers_run
#         self.service_history = service_history
#     def service_charge(self):
#         charge = self.kilometers_run * Vehicle.service_rate
#         print(self.model, "Service Charge =", charge)
#     @classmethod
#     def update_service_rate(cls, rate):
#         cls.service_rate = rate
#     @staticmethod
#     def check_eligibility(age):
#         if age <= 15:
#             return True
#         else:
#             return False
# v1 = Vehicle("Swift", 10000, "Done")
# v2 = Vehicle("i20", 15000, "Pending")
#
# print("Before Updating Service Rate")
# v1.service_charge()
# v2.service_charge()
# print("\nEligibility Check")
# print("Swift:", Vehicle.check_eligibility(10))
# print("i20:", Vehicle.check_eligibility(16))
# Vehicle.update_service_rate(3)
# print("\nAfter Updating Service Rate")
# v1.service_charge()
# v2.service_charge()


# class Inventory:
#     total_items = 0
#     min_stock = 5
#     def __init__(self):
#         self.stock = {}
#     def update_stock(self, item, qty):
#         if item in self.stock:
#             self.stock[item] += qty
#         else:
#             self.stock[item] = qty
#
#         Inventory.total_items += qty
#
#         if Inventory.check_stock(self.stock[item]):
#             print(item, "is below minimum stock")
#         else:
#             print(item, "Stock =", self.stock[item])
#     @classmethod
#     def update_threshold(cls, value):
#         cls.min_stock = value
#     @staticmethod
#     def check_stock(quantity):
#         return quantity < Inventory.min_stock
# i1 = Inventory()
# i2 = Inventory()
#
# print("Inventory 1")
# i1.update_stock("Pen", 10)
# i1.update_stock("Book", 3)
# print("Inventory 2")
# i2.update_stock("Pencil", 8)
# i2.update_stock("Eraser", 2)
# print("Total Items:", Inventory.total_items)
# Inventory.update_threshold(8)
# print("After Updating Threshold")
# i1.update_stock("Book", 1)
# i2.update_stock("Eraser", 1)

# class HotelRoom:
#     base_price = 2000
#     def __init__(self, room_number, nights_booked, guest_name):
#         self.room_number = room_number
#         self.nights_booked = nights_booked
#         self.guest_name = guest_name
#     def total_bill(self):
#         bill = self.nights_booked * HotelRoom.base_price
#         print(self.guest_name, "Total Bill =", bill)
#     @classmethod
#     def update_base_price(cls, price):
#         cls.base_price = price
#     @staticmethod
#     def valid_nights(nights):
#         if nights > 0 and type(nights) == int:
#             return True
#         else:
#             return False
# r1 = HotelRoom(101, 3, "Rahul")
# r2 = HotelRoom(102, 5, "Priya")
# print("Before Base Price Update")
# r1.total_bill()
# r2.total_bill()
# print("Night Validation")
# print("Rahul:", HotelRoom.valid_nights(r1.nights_booked))
# print("Priya:", HotelRoom.valid_nights(r2.nights_booked))
# print("Invalid:", HotelRoom.valid_nights(-2))
# HotelRoom.update_base_price(2500)
# print("After Base Price Update")
# r1.total_bill()
# r2.total_bill()

# class LibraryMember:
#     total_members = 0
#     limit = 5
#
#     def __init__(self, name):
#         self.name = name
#         self.books_borrowed = 0
#         LibraryMember.total_members += 1
#
#     def borrow(self, book):
#         if LibraryMember.check_title(book):
#             if self.books_borrowed < LibraryMember.limit:
#                 self.books_borrowed += 1
#                 print(self.name, "borrowed", book)
#             else:
#                 print(self.name, "Borrow Limit Reached")
#         else:
#             print("Invalid Book Title")
#     @classmethod
#     def update_limit(cls, new_limit):
#         cls.limit = new_limit
#     @staticmethod
#     def check_title(book):
#         return len(book) > 0 and len(book) <= 30
# m1 = LibraryMember("Ravi")
# m2 = LibraryMember("Priya")
# print("Total Members:", LibraryMember.total_members)
# m1.borrow("Python")
# m2.borrow("Java")
# LibraryMember.update_limit(7)
# print("New Borrow Limit:", LibraryMember.limit)
# m2.borrow("C Language")
# print(LibraryMember.check_title("Python"))
# print(LibraryMember.check_title(""))

# class Member:
#     bmi_limit = 25
#     def __init__(self, name, height, weight):
#         self.name = name
#         self.height = height
#         self.weight = weight
#     def check_bmi(self):
#         bmi = self.weight / (self.height * self.height)
#         if bmi <= Member.bmi_limit:
#             print(self.name, "is Fit")
#         else:
#             print(self.name, "is Not Fit")
#         print("BMI =", round(bmi, 2))
#     @classmethod
#     def update_bmi_limit(cls, new_limit):
#         cls.bmi_limit = new_limit
#     @staticmethod
#     def valid_input(height, weight):
#         if height > 0 and weight > 0:
#             return True
#         else:
#             return False
# m1 = Member("Ravi", 1.7, 65)
# m2 = Member("Priya", 1.6, 80)
# print("Input Validation")
# print(Member.valid_input(m1.height, m1.weight))
# print(Member.valid_input(m2.height, m2.weight))
# print("\nBefore Updating BMI Limit")
# m1.check_bmi()
# m2.check_bmi()
# Member.update_bmi_limit(30)
# print("After Updating BMI Limit")
# m1.check_bmi()
# m2.check_bmi()