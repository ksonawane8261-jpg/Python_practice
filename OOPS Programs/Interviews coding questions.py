
# 1 : count frequency of elements
'''
arr=[1,2,2,3,1,4,2]
d={}
for i in arr:
    d[i]=d.get(i,0)+1
print(d)
# {1: 2, 2: 3, 3: 1, 4: 1}p
'''
from select import select

"""
from abc import ABC, abstractmethod

# 1. Encapsulation
class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.__balance = balance   # private variable

    def deposit(self, amount):
        self.__balance += amount
        print(f"{self.name} deposited {amount}, Balance = {self.__balance}")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"{self.name} withdrew {amount}, Balance = {self.__balance}")
        else:
            print("Insufficient Balance!")

    def get_balance(self):
        return self.__balance


# 2. Inheritance + Polymorphism
class SavingsAccount(BankAccount):
    def withdraw(self, amount):   # Overriding method
        if amount <= self.get_balance():
            super().withdraw(amount)
        else:
            print("No overdraft allowed in Savings Account!")


class CurrentAccount(BankAccount):
    def withdraw(self, amount):   # Overriding method
        # Current account allows overdraft up to 1000
        if amount <= self.get_balance() + 1000:
            print(f"{self.name} used overdraft facility!")
            # direct balance update
            self._BankAccount__balance = self.get_balance() - amount
            print(f"Balance after withdrawal = {self.get_balance()}")
        else:
            print("Overdraft limit exceeded!")


# 3. Abstraction
class Loan(ABC):
    def __init__(self, amount):
        self.amount = amount

    @abstractmethod
    def interest(self):
        pass


class HomeLoan(Loan):
    def interest(self):
        return self.amount * 0.08   # 8% interest


class CarLoan(Loan):
    def interest(self):
        return self.amount * 0.10   # 10% interest


# --------------------------
# Testing
# --------------------------

# Encapsulation
acc1 = SavingsAccount("Alice", 1000)
acc1.deposit(500)
acc1.withdraw(2000)   # Polymorphism: savings has no overdraft

acc2 = CurrentAccount("Bob", 500)
acc2.withdraw(1200)   # Polymorphism: current allows overdraft

# Abstraction
loan1 = HomeLoan(100000)
loan2 = CarLoan(200000)

print("Home Loan Interest:", loan1.interest())
print("Car Loan Interest:", loan2.interest())



-----------------------------------------------------------------------------------------

2.from abc import ABC, abstractmethod

# 1. Encapsulation (hiding product price)
class Product:
    def __init__(self, name, price):
        self.name = name
        self.__price = price   # private variable

    def get_price(self):
        return self.__price

    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Invalid Price!")


# 2. Inheritance + Polymorphism
class Electronic(Product):
    def get_price(self):
        # Electronics have 10% discount
        return super().get_price() * 0.9


class Clothing(Product):
    def get_price(self):
        # Clothing has 20% discount
        return super().get_price() * 0.8


# 3. Abstraction (payment method)
class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class CreditCardPayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using Credit Card ✅")


class PayPalPayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using PayPal ✅")


# -------------------------
# Testing
# -------------------------
# Encapsulation
p1 = Electronic("Laptop", 50000)
p2 = Clothing("T-Shirt", 2000)

# Inheritance + Polymorphism (different discounts)
print(f"{p1.name} Final Price: {p1.get_price()}")
print(f"{p2.name} Final Price: {p2.get_price()}")

# Abstraction (choosing payment method)
payment1 = CreditCardPayment()
payment2 = PayPalPayment()

payment1.pay(p1.get_price())   # Pay for laptop
payment2.pay(p2.get_price())   # Pay for t-shirt

-----------------------------------------------------------------------------------
3.

from abc import ABC, abstractmethod

# 1. Encapsulation (private data)
class User:
    def __init__(self, name, wallet_balance):
        self.name = name
        self.__wallet_balance = wallet_balance   # private

    def add_money(self, amount):
        self.__wallet_balance += amount

    def deduct_money(self, amount):
        if amount <= self.__wallet_balance:
            self.__wallet_balance -= amount
            return True
        else:
            print("Insufficient Balance!")
            return False

    def get_balance(self):
        return self.__wallet_balance


# 2. Abstraction (abstract ride class)
class Ride(ABC):
    @abstractmethod
    def calculate_fare(self, distance):
        pass


# 3. Inheritance + Polymorphism
class BikeRide(Ride):
    def calculate_fare(self, distance):
        return distance * 5   # Rs. 5 per km


class CarRide(Ride):
    def calculate_fare(self, distance):
        return distance * 10  # Rs. 10 per km


# -------------------------
# Testing
# -------------------------
# Encapsulation
u1 = User("Alice", 100)

# Polymorphism (same method → different result)
bike = BikeRide()
car = CarRide()

bike_fare = bike.calculate_fare(10)   # 10 km
car_fare = car.calculate_fare(10)     # 10 km

print(f"Bike Ride Fare: {bike_fare}")
print(f"Car Ride Fare: {car_fare}")

# Payment using Encapsulation
if u1.deduct_money(bike_fare):
    print(f"{u1.name} booked a Bike Ride ✅, Remaining Balance: {u1.get_balance()}")
"""




# 1 : Library class
"""
class Library:
    def __init__(self):
        self.books={}   # Dictionary to store books and prices
    def add_book(self,name,price):
        if name

"""
















# *****************   Coding Based Questions For lenze Company ***********************


# ************************  INHERITANCE  ************************************************

# 1 : Single level Inheritance
'''
class Parent:
    def greet(self):
        print("Hello from Parent class")
class Child(Parent):
    def welcome(self):
        print("Welcome from Child class")
c=Child()
c.greet()
c.welcome()
# Welcome from Child class
# Hello from Parent class
'''



# 2 : Multiple Inheritance
"""
class A:
    def showA(self):
        print("This is class A")
class B:
    def showB(self):
        print("This is class B")
class C(A,B):
    def showC(self):
        print("This is class C")
c=C()
c.showA()
c.showB()
c.showC()
# This is class A
# This is class B
# This is class C
"""

# 3 : Multilevel Inheritance
"""
class Grandpa:
    def greet(self):
        print("Hello from Grandpa")
class Father(Grandpa):
    def msg(self):
        print("Message from Father")
class Child(Father):
    def info(self):
        print("Info from child")
c=Child()
c.greet()
c.msg()
c.info()
# Hello from Grandpa
# Message from Father
# Info from child
"""



# 4 : Hierarchical Inheritance :
"""
class Parent:
    def display(self):
        print("It is Parent class")
class Child1(Parent):
    def c1(self):
        print("First Child class")
c1=Child1()
c1.display()
c1.c1()
# It is Parent class
# First Child class

class Child2(Parent):
    def c2(self):
        print("Second Child class")
c2=Child2()
c2.display()
c2.c2()
# It is Parent class
# Second Child class
"""


# 5 : Hybrid Inheritance
'''
class A:
    a=100
class B(A):
    b=200
class C(A):
    c=300
class D(B,C):
    d=400
d=D()
# single
# print(d.b)
# print(d.d)
# multiple
d1=D()
# print(d1.d)
# print(d1.c)
# print(d1.b)
#multilevel
d2=D()
print(d2.d)
print(d2.b)
print(d2.a)
'''


# Q5 : Using "super()" in constructor
"""
class Parent:
    def __init__(self):
        print("Parent Constructor")
class Child(Parent):
    def __init__(self):
        super().__init__()
        print("Child Constructor")
c=Child()
# Parent Constructor
# Child Constructor
"""


# Q6 : Method Overriding Example
"""
class Parent:
    def greet(self):
        print("Parent class method")
class Child(Parent):
    def greet(self):
        super().greet()
        print("Child class method")
c=Child()
c.greet()
# Parent class method
# Child class method
"""


# Q7 : Multiple Inheritance( Calling both parent methods )
"""
class A:
    def greet(self):
        print("Hi from Parent class A")
class B:
    def greet(self):
        print("Hello from Parent class B")
class Child(A,B):
    def greet(self):
        super().greet()
        B.greet(self)    # Hello from Parent class B
        print("Hii from Child Class")
c=Child()
c.greet()   # calls class A because MRO
"""


# Q8 : MRO Error Example :
"""
class A:
    a=100
class B(A):
    b=200
class C(A):
    c=300
class D(B,C):
    d=400 : 
d=D()
print(d.d)
print(d.c)
print(D.mro())   # classname.mro()
"""



# Q9 : Child accessing  Parent variables
"""
class Parent:
    x=100
class Child(Parent):
    def show(self):
        print("Value of X : ", self.x)
c=Child()
c.show()   # Value of X :  100
"""

# Q10 : Diamond program
"""
class A:
    def P1(self):
        print("Parent class 1")
class B(A):
    def P2(self):
        print("Inheriting Parent A into class B")
class C(A):
    def P3(self):
        print("Inheriting Parent A into class C")
class D(B,C):
    def C(self):
        print("Inheriting parent B and C into class D")
d=D()
"""
# print()
'''
class A:
    def greet(self):
        print("Parent class 1")
class B(A):
    def greet(self):
        print("Inheriting Parent A into class B")
class C(A):
    def greet(self):
        print("Inheriting Parent A into class C")
class D(B,C):
    def greet(self):
        print("Inheriting parent B and C into class D")
x=D()
x.greet()
'''


# "super()" in multilevel inheritance
"""
class A:
    def __init__(self):
        print("Class A")
class B(A):
    def __init__(self):
        super().__init__()
        print("class B")
class C(B):
    def __init__(self):
        super().__init__()
        print("Class C")
c=C()
# Class A
# class B
# Class C
"""


# Q 8 :  Access specific parent method in multiple inheritance
"""
class A:
    def greet(self):
        print("Hello from Parent class A")
class B:
    def greet(self):
        print("Hello from Parent Class B")
class Child(A,B):
    def show(self):
        print("Show method")
c=Child()
c.show()
c.greet()
"""

# Q 9 : Constructor overriding Example
"""
class Parent:
    def __init__(self):
        print("Parent constructor")
class Child(Parent):
    def __init__(self):
        # super().__init__()
        print("Child class constructor")
c=Child()
"""





# ************************************* ENCAPSULATION  ***************************************

# Example of Encapsulation with private variables
"""
class Student:
    def __init__(self, name, marks):
        self.__name=name
        self.__marks=marks
    def get_name(self):
        return self.__name
    def set_marks(self,marks):
        if 0<=marks <=100:
            self.__marks=marks
        else:
            print("Invalid marks")
    def display(self):
        print(f" Student name is {self.__name} and marks will be {self.__marks}")
s=Student("Aman",78)
s.display()          # Student name is Aman and marks will be 78
print(s.get_name())  # Aman
s.set_marks(90)      # Student name is Aman and marks will be 98
s.display()
"""



# Demonstraiting protected members
"""
class Employee:
    def __init__(self,salary):
        self._salary=salary
class Manager(Employee):
    def show(self):
        print(f"Employee salary will be {self._salary}")
m=Manager(45000)
m.show()
# Employee salary will be 45000
"""


# Private members and name mangling --> Name mangling is used To access private variable outside
"""
class Bank:
    def __init__(self,balance):
        self.__balance=balance
    def show(self):
        print(f"Employee balance is {self.__balance}")
b=Bank(5700000)
b.show()   # Employee balance is 5700000

# Accessing private variable with name mangling
print(b._Bank__balance) # 5700000
"""



# ****************************  ABSTRACTION  *********************************


# Abstract class Example
"""
from abc import ABC,abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    def __init__(self,r):
        self.r=r
    def area(self):
        return 3.14 * self.r * self.r
c=Circle(3)
print("Area of Circle : ",c.area())
"""


"""
class Employee:
    def __init__(self,name,basicsalary,bonus):
        self.name=name
        self.basicsalary=basicsalary
        self.bonus=bonus
        # print(f"Employee name is {name} and salary is {basicsalary} and bonus will be {bonus}")

    def calculate_monthly_salary(self,includeBonusflag=False):
        if includeBonusflag:
            return self.basicsalary + self.bonus
        return self.basicsalary

    def calculate_annual_salary(self,includeBonusflag=False):
        return self.calculate_monthly_salary(includeBonusflag)*12

e=Employee("Alice",20000,5000)
print("Name : ",e.name)
print("Monthly salary : Rs. ",e.calculate_monthly_salary(includeBonusflag=True))
print("Annual salary : Rs. ",e.calculate_annual_salary(includeBonusflag=True))
"""


'''
employees={
    'E101':{'name':'Alice', 'dept':'HR','salary':50000},
    'E102':{'name':'Bob', 'dept':'IT','salary':60000},
    'E103':{'name':'Charlie', 'dept':'Finance','salary':55000},
     'E104':{'name':'David', 'dept':'IT','salary':62000},
    }

def get_It_Finance(employees):
    res=[]
    for emp_id,emp_data in employees.items():
        if emp_data['dept'] in ['IT','Finance']:
            res.append(emp_data['name'])
    return res
print(get_It_Finance(employees))
'''




"""
class BankAccount:
    def __init__(self,acc_number,balance):
        self.acc_number=acc_number
        self.balance=balance
        print()
    def deposit(self,amount):
        self.balance+=amount
        print(f"Balance after Depositing {amount} amount will be {self.balance} ")

    def withdraw(self,amount):
        if amount < self.balance:
            self.balance-=amount
        print(f"Remaining balance after withdrawing {amount} will be {self.balance} ")
    def get_balance(self):
        return self.balance
b=BankAccount(12345678,0)
b.deposit(1000)
b.withdraw(500)
b.get_balance()
"""


'''
dict1 = {'a':1, 'b':2, 'c':3}
dict2 = {'b':3, 'c':4, 'd':5}
# output : {'a':1,'b':5,'d':5}
'''
"""
dict1 = {'a':1, 'b':2, 'c':3}
dict2 = {'b':3, 'c':4, 'd':5}

def merge_dict(dict1,dict2):
    d={}
    for key in set(dict1)|set(dict2):
        if key in dict1 and key in dict2:
            d[key]=dict1[key]+dict2[key]
        elif key in dict1:
            d[key]=dict1[key]
        else:
            d[key]=dict2[key]
    return d
print(merge_dict(dict1,dict2))
# {'d': 5, 'a': 1, 'b': 5, 'c': 7}
"""


'''
d1 = {'a':1, 'b':2, 'c':3}
d2 = {'b':3, 'c':4, 'd':5}
merged = {}

for key in set(d1) | set(d2):
    if key in d1 and key in d2:
        merged[key] = [d1[key], d2[key]]
    else:
        merged[key] = d1.get(key, d2.get(key))

print(merged)
'''





