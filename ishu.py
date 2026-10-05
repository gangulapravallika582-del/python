# def create_password(password):
#     def inner(other):
#         if password==other:
#             print("Access Granted")
#         else:
#             print("Access Denied")
#     return inner
# k=create_password("abcd")
# k("abcd")
# k(1234)
from enum import nonmember
from os import name


# class Book:
#     total_books=0
#     def __init__(self,title,author):
#         self.title=title
#         self.author=author
#         Book.total_books+=1
#     @classmethod
#     def from_string(cls,book_str):
#         title,author=book_str.split("-")
#         if cls.valid(title):
#             b = Book(title, author)
#             return b
#         else:
#             return f"Title has atleast 3 characters"
#     @staticmethod
#     def valid(title):
#         return len(title)>3
# b1=Book.from_string("Wings_of_Fire-APJ_Abdulkalam")
# b2=(Book.from_string("abcd-Sanddep"))
# print(b2.title,b2.author)
# print(b1.title,b1.author)

# class Student:
#     def __init__(self, id, name, marks):
#         self.id = id
#         self.name = name
#         self.marks = marks
#
#     def __gt__(self, o2):
#         return self.marks > o2.marks
#
#     def __lt__(self, o2):
#         return self.marks < o2.marks
#
#     def __eq__(self, o2):
#         return self.marks == o2.marks
#
#     def __hash__(self):
#         return hash(self.id)
#
#     def __repr__(self):
#         return self.name
#
# s1 = Student(60, "pravi", 90)
# s2 = Student(60, "sita", 95)
# s = {s1, s2}
# print(s)

# class Vowel:
#     def __init__(self, string):
#         self.string = string
#         self.index = 0
#
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.index < len(self.string):
#             ch = self.index
#             self.index += 1
#             if self.string[ch].lower() in "aeiou":
#                 return self.string[ch]
#         else:
#             raise StopIterationffff4
# string =input('Enter a String : ')
# for vowel in Vowel(string):
#     print(vowel)


# class HighestIterator:
#     def __init__(self, numbers):
#         self.numbers = numbers
#         self.index = 0
#         self.highest = float('-inf')
#
#     def __iter__(self):
#         return self
#
#     def __next__(self):
#         if self.index >= len(self.numbers):
#             raise StopIteration
#
#         if self.numbers[self.index] > self.highest:
#             self.highest = self.numbers[self.index]
#
#         self.index += 1
#         return self.highest
# a = [7,5,3,8,6,2,10]
# for x in HighestIterator(a):
#     print(x)


# from pdf

# 1

# def fun(x):
#     for i in range(1,x+1):
#         yield i
# n=int(input())
# for num in fun(n):
#     print(num)

# 2

# def fun(x):
#     for i in range(1,x+1):
#         if (i%2==0):
#             yield i
# n=int(input())
# for num in fun(n):
#     print(num)

# 3

# def fun(x):
#     for i in range(len(x)):
#         yield i
# n=input()
# for num in fun(n):
#     print(n[num])

# 4

# def fun(x):
#     for i in range(len(x)-1,-1,-1):
#         yield x[i]
# n=input()
# for num in fun(n):
#     print(num)

# 5

# def fun(x):
#     for i in range(len(x)):
#         if x[i].lower() in 'aeiou':
#             yield i
# n=input()
# for num in fun(n):
#     print(n[num])

# 6

# def fun(x):
#     for i in range(len(x)):
#         if x[i] in '0123456789':
#             yield i
# n=input()
# for num in fun(n):
#     print(n[num])

# 7

# def fun(x):
#     for i in range(1,len(x)+1):
#         yield i**2
# n=list(map(int,input().split()))
# for num in fun(n):
#     print(num,end=" ")

# 8

# def fun(x):
#     while(x>0):
#         dig=x%10
#         x//=10
#         yield dig
# n=int(input())
# for num in fun(n):
#     print(num,end=" ")
#
# # 9
#
# def fun(x):
#     t=0
#     for num in x:
#         t+=num
#         yield t
# n=list(map(int,input().split()))
# for num in fun(n):
#     print(num,end=" ")
#

# l = list(map(int, input().split()))
# s = [x * x for x in l]
# print(s)

# Given a list of marks, create a new list containing "Pass" if the mark is greater than or equal to 40, otherwise "Fail".
# marks = [10,40,42,39,52,49]
# result = ["Pass" if mark >= 40 else "Fail" for mark in marks]
# print(result)

# Given a list containing duplicate numbers, create a set containing only the unique even numbers using set comprehension.
# 	numbers = [10, 15, 10, 20, 25, 20, 30, 35, 30]
# l = [10, 15, 10, 20, 25, 20, 30, 35,45]
# c= {x for x in l if x % 2 == 0}
# print(c)

# Given a list of words, create a set containing the lengths of the words using set comprehension.
# 	words = ["Python", "Java", "C", "Django", "Python"]
# l=["Python","java","c","Django","Python"]
# r = {len(l) for l in l}
# print(r)


# class A:
#     def m1(self):
#         print("A class")
# class B(A):
#     def m2(self):
#         print("B class")
# b1=B()
# b1.m2()
# a1=A()
# a1.m1()
# class Bank:
#     def __init__(self, balance=0):
#         self.balance = balance
#
#     def deposit(self, amount):
#         self.balance += amount
#         print("Deposited:", amount)
#
#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#             print("Withdrawn:", amount)
#         else:
#             print("Insufficient balance")
#
#     def check_balance(self):
#         print("Current Balance:", self.balance)
#
#
# class User(Bank):
#     def __init__(self, name, balance=0):
#         super().__init__(balance)
#         self.name = name
#salary
#     def display_name(self):
#         print("User Name:", self.name)
#
#
# # Create user object
# u = User("Pravallika", 5000)
#
# u.display_name()
# u.deposit(2000)
# u.withdraw(1500)
# u.check_balance()


# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
#     def display_details(self):
#         print("Employee Name:", self.name)
#         print("Salary:", self.salary)
# class Manager(Employee):
#     def __init__(self, name, salary, bonus):
#         super().__init__(name, salary)
#         self.bonus_amount = bonus
#     def bonus(self):
#         return self.bonus_amount
# s = Manager("Pravi", 400, 100)
#
# s.display_details()
# print("Bonus:", s.bonus())
# print("Total Salary:", s.salary + s.bonus())


# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def display_marks(self):
#         print("Student Name:", self.name)
#         print("Marks:", self.marks)
# class Result:
#     def check_result(self):
#         if self.marks >= 35:
#             print("Result: Pass")
#         else:
#             print("Result: Fail")
# s = Result("Pravi", 75)
# s.display_marks()
# s.check_result(1
#
#

# class FoodCourt(Restaurant):
#     def display_menu(self):
#         print("----- MENU -----")
#         print("Pizza   - ₹150")
#         print("Burger  - ₹100")
#         print("Biryani - ₹200")
#         print("Noodles - ₹120")
#
#     def order(self):
#         self.total = 0
#
#         while True:
#             item = input("Enter food item (or 'done' to finish): ").lower()
#
#             if item == "done":
#                 break

    #         price = self.menu(item)
    #
    #         if price == 0:
    #             print("Item not available")
    #         else:
    #             self.total += price
    #             print(item, "added - ₹", price)
    #
    #     self.billing()
    #
    # def billing(self):
    #     packing_charge = 20
    #     print("----- BILL -----")
#         print("Food Total: ₹", self.total)
#         print("Packing Charge: ₹", packing_charge)
#         print("Total Bill: ₹", self.total + packing_charge)
# class Customer(FoodCourt):
#     pass
# c = Customer()
#
# c.display_menu()
# c.order()

class cab:
    def calc (self,dis,v):
        m=0
        if v=="bike":
            m=34+(dis*4)
        elif v=="auto":
            m=50+(dis*10)
        elif v=="car":
            m=60+(dis*30)
        else:
            m=70+(dis*20)
        return m
class uber(cab):
    def __init__(self,n,a):
        self.name=n
        self.age=a
        self.v_booked=none
        self.dis=0
    def menu(self):
        print("bike 60rs +tax")
        print("auto 120rs +tax")
        print("cab 200rs +tax")
    def booking(self):
        self.menu()
        print("1.bike 2.auto 3.car")
        user=input("choose the vehicle:")
        self.v_booked="bike"if user==1 else"auto" if user==2 else "car" if user==3
        self.dis=int(input("enter the distance travel in km:"))
        self.billing()
    def billing(self):
        bill=self.calc(self.dis,self.v_booked)
        bill+=(bill*0.1)
        if bill>1000:
            bill-=(bill*0.15)
        print(f"your bill {bill}rs")





