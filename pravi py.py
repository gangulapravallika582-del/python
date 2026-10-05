# class Car:
#     fuel_type = "Petrol"
#
#     def __init__(self, make, model, year, price):
#         self.make = make
#         self.model = model
#         self.year = year
#         self.price = price
#
# # Creating objects
# car1 = Car("Toyota", "Innova", 2022, 2000000)
# car2 = Car("Hyundai", "Creta", 2023, 1800000)
#
# # Printing attributes of car1
# print("Car 1")
# print("Make:", car1.make)
# print("Model:", car1.model)
# print("Year:", car1.year)
# print("Price:", car1.price)
# print("Fuel Type:", Car.fuel_type)
#
# print()


# class Traced:
#
#     def __new__(cls):
#         print("__new__() called")
#         return super().__new__(cls)
#
#     def __init__(self):
#         print("__init__() called")
#
# # Creating first object
# print("Creating Object 1")
# obj1 = Traced()
#
# print()
#
# # Creating second object
# print("Creating Object 2")
# obj2 = Traced()


# class Employee:
#     employee_count = 0
#
#     def __init__(self, name):
#         self.name = name
#         Employee.employee_count += 1
# e1 = Employee("Ravi")
# e2 = Employee("Sneha")
# e3 = Employee("Kiran")
# e4 = Employee("Divya")
#
# # Printing employee count
# print("Employee Count:", Employee.employee_count)

# class Student:
#
#     def __init__(self, name, age, gpa):
#         self.name = name
#         self.age = age
#         self.gpa = gpa9
# s1 = Student("Ravi", 20, 8.5)
# print("Before adding city:")
# print(s1.__dict__)
# setattr(s1, "city", "Hyderabad")
# print("\nAfter adding city:")
# print(s1.__dict__)
# print("\nStudent.__dict__:")
# print(Student.__dict__)

# class Student:
#     pass
#
# def identify(obj):
#     print("Object:", obj)
#     print("Class Name:", obj.__class__.__name__)
#     print("type(obj):", type(obj))
#     print("obj.__class__:", obj.__class__)
#     print("Same?", type(obj) == obj.__class__)
#     print()
#
# # Test with different objects
# identify(10)
# identify("Hello")
# identify([1, 2, 3])
# identify(Student())


# class Vehicle:
#     pass
#
# class Car(Vehicle):
#     pass
#
# class ElectricCar(Car):
#     pass
#
# # Create an object
# e = ElectricCar()
#
# # Check the type using isinstance()
# print(isinstance(e, ElectricCar))
# print(isinstance(e, Car))
# print(isinstance(e, Vehicle))
# print(isinstance(e, object))

# class Student:
#     total_students = 0
#
#     def __init__(self, name, age, gpa):
#         self.name = name
#         self.age = int(age)
#         self.gpa = float(gpa)
#         Student.total_students += 1
#
#     @classmethod
#     def from_csv(cls, csv_string):
#         name, age, gpa = csv_string.split(",")
#         return cls(name, age, gpa)
#     @classmethod
#     def get_total(cls):
#         return cls.total_students
# s1 = Student.from_csv("Ravi,20,8.5")
# s2 = Student.from_csv("Sneha,21,9.2")
# print("Student 1:", s1.name, s1.age, s1.gpa)
# print("Student 2:", s2.name, s2.age, s2.gpa)
# print("Total Students:", Student.get_total())


# class Library:
#     library_name = "City Library"
#
#     def __init__(self, member_name):
#         if member_name == "":
#             raise ValueError("Member name cannot be empty")
#
#         self.member_name = member_name
#         self.books = []
#     def add_book(self, title):
#         if Library.is_valid_title(title):
#             self.books.append(title)
#             print(title, "added successfully")
#         else:
#             print("Invalid book title")
#     @classmethod
#     def create_guest(cls):
#         return cls("Guest")
#     @staticmethod
#     def is_valid_title(title):
#         return isinstance(title, str) and title.strip() != ""
# lib1 = Library("Pravallika")
# print("Library Name:", Library.library_name)
# print("Member Name:", lib1.member_name)
# print("Books:", lib1.books)
# lib1.add_book("Python Programming")
# lib1.add_book("Data Structures")
# lib1.add_book("")      # Invalid title
# print("Books after adding:", lib1.books)

# guest = Library.create_guest()
# print("\nGuest Member:", guest.member_name)
# print("Guest Books:", guest.books)
# print("\nValid Title:", Library.is_valid_title("Machine Learning"))
# print("Invalid Title:", Library.is_valid_title(""))

# class PasswordUtils:
#     @staticmethod
#     def is_strong(password):
#         has_digit = False
#         has_upper = False
#         for i in password:
#             if i.isdigit():
#                 has_digit = True
#             if i.isupper():
#                 has_upper = True
#         if len(password) >= 8 and has_digit and has_upper:
#             return True
#         else:
#             return False
#     @staticmethod
#     def generate_hint(password):
#         return password[:2] + "***"
#     @staticmethod
#     def validate_email(email):
#         if "@" in email and "." in email:
#             return True
#         else:
#             return False
# password = "Hello123"
# print("Strong Password:", PasswordUtils.is_strong(password))
# print("Password Hint:", PasswordUtils.generate_hint(password))
# email = "user@gmail.com"
# print("Valid Email:", PasswordUtils.validate_email(email))



# from functools import reduce
# sales = [
#     {"item": "Pen", "price": 10, "qty": 5},
#     {"item": "Bag", "price": 500, "qty": 0},
#     {"item": "Book", "price": 120, "qty": 3},
#     {"item": "Eraser", "price": 5, "qty": 10},
# ]
# total_revenue = reduce(
#     lambda x, y: x + y,
#     map(
#         lambda x: x["price"] * x["qty"],
#         filter(
#             lambda x: x["qty"] != 0,
#             sales
#         )
#     )
# )
# print("Grand Total Revenue =", total_revenue)

# def registration():
#     print("Registration Page")
#     name = input("Enter your name: ")
#     password = input("Enter password: ")
#     print("Registration successful for", name)
#
#
# def login():
#     print("Login Page")
#     name = input("Enter username: ")
#     password = input("Enter password: ")
#     print("Login successful for", name)
#
#
# def profile():
#     print("Profile Page")
#     print("User profile details displayed")
#
#
# # Storing function references in dictionary
# operations = {
#     "1": registration,
#     "2": login,
#     "3": profile
# }
#
#
# while True:
#     print("\nMenu")
#     print("1. Registration")
#     print("2. Login")
#     print("3. Profile")
#     print("4. Exit")
#
#     choice = input("Enter your choice: ")
#
#     if choice == "4":
#         print("Exiting Application")
#         break
#
#     elif choice in operations:
#         function = operations[choice]
#         function()
#
#     else:
#         print("Invalid Choice")