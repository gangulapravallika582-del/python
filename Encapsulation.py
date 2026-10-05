## 1 

class Bank:
    def __init__(self, name, account, pin):
        self.name = name
        self._account = account
        self.__pin = pin
        self.__balance = 0
    @property
    def balance(self):
        return self.__balance
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited:", amount)
        else:
            print("Invalid deposit amount")
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            print("Amount withdrawn:", amount)
    @property
    def account(self):
        return self._account
b1 = Bank("Reema", 8345678, 1234)
b1.deposit(1000)
print("Balance:", b1.balance)
b1.withdraw(300)
print("Balance:", b1.balance)
b1.withdraw(800)
print("Balance:", b1.balance)

## 2

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = 0
        self.update_marks(marks)
    @property
    def marks(self):
        return self.__marks
    def update_marks(self, marks):
        if marks >= 0 and marks <= 100:
            self.__marks = marks
            print("Marks updated")
        else:
            print("Invalid marks")
s1 = Student("Reema", 85)
print("Marks:", s1.marks)
s1.update_marks(95)
print("Marks:", s1.marks)
s1.update_marks(150)
print("Marks:", s1.marks)
s1.marks = 200

## 3

class SecureFile:
    def __init__(self, content, password):
        self.__content = content
        self.__password = password
        self.__log = []
    def read(self, password):
        if password == self.__password:
            return self.__content
        else:
            self.__log.append("Unauthorized attempt")
            return "Access Denied"
s1 = SecureFile("This is my secret file", 1223)
print(s1.read(1223))
print(s1.read(1111))
print(s1.read(2222))


## 4

class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary
        self.__log=[]
    def get_salary(self):
        self.__log.append("Salary access attempted")
        return self.__salary
    def update_salary(self,new_salary):
        if new_salary>self.__salary:
            self.__salary=new_salary
            print("Salary updated")
        else:
            print("Salary cannot be decreased")
    def show_log(self):
        return self.__log
e1=Employee("Reema",30000)
print(e1.get_salary())
e1.update_salary(35000)
print(e1.get_salary())
e1.update_salary(25000)
print(e1.get_salary())
print(e1.show_log())
