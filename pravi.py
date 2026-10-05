# class Student:
#    def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks
#    def is_passed(self):
#         return self.marks > 40
# s1 = Student("Ravi", 65)
# s2 = Student("Sneha", 35)
# if s1.is_passed():
#     print(s1.name, "has Passed")
# else:
#     print(s1.name, "has Failed")
#
# if s2.is_passed():
#     print(s2.name, "has Passed")
# else:
#     print(s2.name, "has Failed")



# class Employee:
#
#     company_name = "TechCorp"
#
#     def __init__(self, name):
#         self.name = name
#     @classmethod
#     def change_company(cls, new_name):
#         cls.company_name = new_name
#
#
# e1 = Employee("Ravi")
# e2 = Employee("Sneha")
# print(e1.name, e1.company_name)
# print(e2.name, e2.company_name)
#
# Employee.change_company("Google")
# print("\nAfter changing company:")
# print(e1.name, e1.company_name)
# print(e2.name, e2.company_name)

# class MathOps:
#
#     @staticmethod
#     def is_even(num):
#         return num % 2 == 0
# print(MathOps.is_even(10))
# obj = MathOps()
# print(obj.is_even(7))

# class Car:
#     wheels = 4
#     def __init__(self, mileage):
#         self.mileage = mileage   # Instance attribute
#     def display_specs(self):
#         print("Mileage:", self.mileage)
#         print("Wheels:", self.wheels)
#     @classmethod
#     def change_wheels(cls, new_wheels):
#         cls.wheels = new_wheels
#car1 = Car(20)
# car2 = Car(25)
# print("Before changing wheels:")
# car1.display_specs()
# print()
# car2.display_specs()
# Car.change_wheels(6)
# print("\nAfter changing wheels:")
# car1.display_specs()
# print()
# car2.display_specs()

# class Temperature:
#
#     def __init__(self, celsius):
#         self.celsius = celsius
#
#     @staticmethod
#     def to_fahrenheit(celsius):
#         return (celsius * 9 / 5) + 32
#
#     def show_conversion(self):
#         fahrenheit = Temperature.to_fahrenheit(self.celsius)
#         print("Celsius:", self.celsius)
#         print("Fahrenheit:", fahrenheit)
#
#
# temp = Temperature(25)
# temp.show_conversion()
# #
# #
#

# class Book:
#     total_books = 0   # Class variable
#     def __init__(self, title, author):
#         self.title = title
#         self.author = author
#         Book.total_books += 1
#     @classmethod
#     def from_string(cls, book_str):
#         title, author = book_str.split("-")
#         return cls(title, author)
#     @staticmethod
#     def is_valid_title(title):
#         return len(title) >= 3
# title1 = "Python"
#
# if Book.is_valid_title(title1):
#     b1 = Book(title1, "Guido")
#     print("Book created successfully")
# else:
#     print("Invalid title")
# book_data = "Java-James"
# title2 = book_data.split("-")[0]
# if Book.is_valid_title(title2):
#     b2 = Book.from_string(book_data)
#     print("Book created successfully")
# else:
#     print("Invalid title")
# print("\nBook 1 Details:")
# print("Title:", b1.title)
# print("Author:", b1.author)
# print("\nBook 2 Details:")
# print("Title:", b2.title)
# print("Author:", b2.author)
# print("\nTotal Books:", Book.total_books)
# print("\nInvalid Title Check:")
# print(Book.is_valid_title("AI"))


# class Employee:
#     bonus_rate = 0.1   # Class variable
#     def __init__(self, name, base_salary):
#         self.name = name
#         self.base_salary = base_salary
#     def final_salary(self):
#         return self.base_salary + (self.base_salary * Employee.bonus_rate)
#     @classmethod
#     def update_bonus(cls, new_rate):
#         cls.bonus_rate = new_rate
#     @staticmethod
#     def is_valid_salary(sal):
#         return sal > 0
# if Employee.is_valid_salary(50000):
#     emp1 = Employee("Ravi", 50000)
# if Employee.is_valid_salary(60000):
#     emp2 = Employee("Sneha", 60000)
# print("Before updating bonus:")
# print(emp1.name, "Final Salary:", emp1.final_salary())
# print(emp2.name, "Final Salary:", emp2.final_salary())
# # Update bonus rate for all employees
# Employee.update_bonus(0.2)
# print("\nAfter updating bonus:")
# print(emp1.name, "Final Salary:", emp1.final_salary())
# print(emp2.name, "Final Salary:", emp2.final_salary())

# class Course:
#     total_students = 0   # Class variable
#     def __init__(self, student_name):
#         self.student_name = student_name   # Instance variable
#     def enroll(self):
#         Course.total_students += 1
#         print(self.student_name, "enrolled successfully")
#     @classmethod
#     def show_total(cls):
#         print("Total Students:", cls.total_students)
#     @staticmethod
#     def is_eligible(age):
#         return age >= 18
# if Course.is_eligible(20):
#     s1 = Course("Ravi")
#     s1.enroll()
# if Course.is_eligible(19):
#     s2 = Course("Sneha")
#     s2.enroll()
# if Course.is_eligible(17):
#     s3 = Course("Kiran")
#     s3.enroll()
# else:
#     print("Kiran is not eligible")
#Course.show_total()


# class BankAccount:
#
#     bank_name = "State Bank"
#
#     def __init__(self, holder, balance):
#         self.holder = holder
#         self.balance = balance
#     def deposit(self, amount):
#         if BankAccount.validate_amount(amount):
#             self.balance += amount
#             print(amount, "deposited successfully")
#         else:
#             print("Invalid deposit amount")
#     @classmethod
#     def change_bank_name(cls, new_name):
#         cls.bank_name = new_name
#     @staticmethod
#     def validate_amount(amount):
#         return amount > 0
# acc1 = BankAccount("Ravi", 5000)
# acc2 = BankAccount("Sneha", 8000)
# print("Bank Name:", BankAccount.bank_name)
# print(acc1.holder, "Balance:", acc1.balance)
# print(acc2.holder, "Balance:", acc2.balance)
# print("\nTransactions:")
# acc1.deposit(2000)
# acc2.deposit(-500)
# print("\nAfter Transactions:")
# print(acc1.holder, "Balance:", acc1.balance)
# print(acc2.holder, "Balance:", acc2.balance)
# BankAccount.change_bank_name("National Bank")
# print("\nUpdated Bank Name:", BankAccount.bank_name)
# print(acc1.holder, "Bank:", acc1.bank_name)
# print(acc2.holder, "Bank:", acc2.bank_name)


# class Student:
#     passing_marks = 40   # Class variable
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks
#     def result(self):
#         if self.marks >= Student.passing_marks:
#             print(self.name, "Passed")
#         else:
#             print(self.name, "Failed")
#     @classmethod
#     def update_passing_marks(cls, new_marks):
#         cls.passing_marks = new_marks
#     @staticmethod
#     def grade_category(marks):
#         if marks >= 90:
#             return "A"
#         elif marks >= 60:
#             return "B"
#         else:
#             return "C"
# s1 = Student("Ravi", 75)
# s2 = Student("Sneha", 35)
# s3 = Student("Kiran", 90)
# print("Before updating passing marks:")
# print(s1.name, "Grade:", Student.grade_category(s1.marks))
# s1.result()
# print(s2.name, "Grade:", Student.grade_category(s2.marks))
# s2.result()
#
# print(s3.name, "Grade:", Student.grade_category(s3.marks))
# s3.result()
# Student.update_passing_marks(60)
# print("After updating passing marks to 60:")
# print(s1.name, "Grade:", Student.grade_category(s1.marks))
# s1.result()
# print(s2.name, "Grade:", Student.grade_category(s2.marks))
# s2.result()
# print(s3.name, "Grade:", Student.grade_category(s3.marks))
# s3.result()