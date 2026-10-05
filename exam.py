# # # # # # class Book:
# # # # # #     total=0
# # # # # #     def __init__(self,t,A):
# # # # # #         self.title=t
# # # # # #         self.Author=A
# # # # # #         Book.total+=1
# # # # # #     @classmethod
# # # # # #     def from_string(cls,book_str):
# # # # # #         t,A=book_str.split("_")
# # # # # #         if cls.is_valid(t):
# # # # # #             return Book(t,A)
# # # # # #         else:
# # # # # #             print("Invalid title")
# # # # # #     @staticmethod
# # # # # #     def is_valid(t):
# # # # # #         return len(t)>3
# # # # # class car:
# # # # #     wheels='A'
# # # # #     def __init__(self,m):
# # # # #         self.mileage=m
# # # # #     def display_specs(self):
# # # # #         print(f"mileage:{self.mileage}")
# # # # #         print(f"wheels:{self.wheels}")
# # # # #     @classmethod
# # # # #     def change(cls,new):
# # # # #         cls.wheels=new
# # # # #         print(f"wheels:{cls.wheels}")
# # # # # c2=car(15)
# # # # # c1=car(20)
# # # # # c1.display_specs()
# # # # # c1.change(8)
# # # # #
# # # # #
# # # # class employee:
# # # #     bonus_rate=0.1
# # # #     def __init__(self,n,sal):
# # # #         self.Name=n
# # # #         self.base_sal=sal
# # # #     def final_sal(self):
# # # #         k=self.base_sal+(self.base_sal*self.bonus_rate)
# # # #         print(f"final_sal:{k}")
# # # #     @classmethod
# # # #     def update_bonus(cls,new_rate):
# # # #         cls.bonus_rate=new_rate
# # # #     @staticmethod
# # # #     def is_valid(c):
# # # #         return sal>10000
# # # # c1=employee("pravi",30000)
# # # # c2=employee("reema",400000)
# # # # c1.final_sal()
# # # # c2.final_sal()
# # #
# #
# # class LibraryMember:
# #     total=0
# #     limit=5
# #     def __init__(self,n):
# #         self.name=n
# #         self.books_borrowed=0
# #     def borrow_books(self,qty):
# #         k=self.books_borrowed+qty
# #         if k<=LibraryMember.limit:
# #               self.books_borrowed=k
# #         else:
# #             print("limit exceeeded")
# #     @classmethod
# #     def update(cls,nl):
# #         cls.limit=nl
# #     @staticmethod
# #     def valid(t):
# #         return len(t)>=8
# # e1=LibraryMember("pravi")
# # e2=LibraryMember("reema")
# # print(e1.valid("password"))
# # print(e1.valid("hello"))
# # LibraryMember.update(10)
# # print(LibraryMember.limit)
#
# class student:
#     def __init__(self,m):
#         self.marks=m
#     def __add__(self,0):
#         return self.marks+0,marks
# s1=student(90)
# s2=student(39)
# print(s1+s2)
# print(student __add__(s1+s2))
#

class bank:
    def __init__(self,acc,pin):
        self.acc=acc
        self.pin=pin
        self.bal=0
    def valid_pin(self):
        p=int(input("enter your pin"))
        return p==self.pin
    def __add__(self,o2):
        if o2>0:
            self.bal+=o2
            return"deposited successfull"
        else:
            return"Invalid money"
    def __sub__(self,o2):
        if self.valid_pin():
            if (0<o2<=self.bal):
                self.bal-=o2
            return"withdraw successfully"
        else:
            return"insufficient funds"
   else:
        return"Invalid pin"
    b1=bank(1236,123)
    b1+50000
    b1-2000


