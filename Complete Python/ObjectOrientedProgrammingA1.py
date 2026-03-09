"""
# How to create class
class Test:
    ...

class Test:
    pass
"""
from mimetypes import inited

# How to create object
# syntax : new_variable=classname()

'''
class First_Day:
    pass

z=First_Day()     # ---> object creation
print(z)          # Pointing to main class object address <__main__.First_Day object at 0x000001F0DFB47D70>


z1=First_Day
print(z1)        # ---> Pointing to main class <class '__main__.First_Day'>

'''

# ACCESSING CLASS VARIABLES BY TWO WAYS
#  1: ---> BY USING CLASS NAME
#  2: ---> BY CREATING OBJECT

"""
class EMP:
    name="ABC"
    sal=100
    EID=101

t=EMP()
# print(EMP.__doc__) # doc string --> showing the title of the class description
# help(EMP) # help will showing complete data present inside the class... it wll give detailed descreption of class

#Accessing class variables by creating object
print(t.name)
print(t.sal)
print(t.EID)

# Accessing class variables using class name
print(EMP.name)
print(EMP.sal)
print(EMP.EID)
"""

'''
# BY USING SINGLE CLASS , WE CAN CREATE MULTIPLE OBJECTS

class PYTHON:
    sub1=100
    sub2=200

t=PYTHON()
t1=PYTHON()

# Before modification
print(PYTHON.sub1) #100
print(t.sub1)      #100
print(t1.sub1)     #100

# After modification through ClassName
PYTHON.sub1=300

print(PYTHON.sub1)  #300
print(t.sub1)      #300
print(t1.sub1)     #300


# modification through object t

t.sub1=700
print(PYTHON.sub1) #300
print(t.sub1)      #700
print(t1.sub1)     #300

# Again modification in class

PYTHON.sub1=500
print(PYTHON.sub1) #500
print(t.sub1)      #700
print(t1.sub1)     #500

'''

"""

class ClassRoom:
    '''Python Full Stack Subjects'''
    sub1='Python'
    sub2='SQL'
    sub3='Web-Tech'
    sub4='Framework'
x=ClassRoom()
print(ClassRoom.__doc__)
help(ClassRoom)

"""

'''
# Method without passing any object address argument
class Sample:
    def demo(self):        # ---> instance method
        print('Good Morning')
        print(self)
s=Sample()
# print(s)    # output --> <__main__.Sample object at 0x000001B195949A00>
# calling through object
# s.demo()            # output --> <__main__.Sample object at 0x000001BB502D99A0>
# calling through classname
Sample.demo(s)

'''

"""
# INSTANCE METHOD WITHOUT ARGUMENT

class Employee:
    def sal_cal(self):
        sal=8000
        print(f"Your total salary is {sal}")
e=Employee()
# calling through object
e.sal_cal()    # output --> Your total salary is 8000

# calling through classname
Employee.sal_cal(e) # output--> Your total salary is 8000

"""

'''
# INSTANCE METHOD WITH ARGUMENT

class Employee:
    def sal_cal(self,sal):
        print(f"Monthly salary is RS {sal}, with 1000 OT Total salary is RS {sal+1000}")
e=Employee()
# calling through object
e.sal_cal(10000)
 
# calling through classname
Employee.sal_cal(e,7500)


'''


# To access local variable present in the method,to be access in outside the class
# then we go for return keyword

'''
# wap to check name is palindrome or not
class Palindome:
    def check_pal(self):
        name=eval(input("Enter any string: "))
        if name==name[::-1]:
            return True,name
        else:
            return False,name
# Palindome.check_pal(name)
p=Palindome()
print(p.check_pal())

'''


"""
# WAP to check data is individual or collection data type
class Datatype:
    def check_dtype(self):
        data=eval(input("Enter any data : "))
        return data, type(data)
d=Datatype()
print(d.check_dtype())
"""



# accessing class variables inside the instance method --> 1. by using classname 2: by using object that is "self"
# self is a special variable pointing to current object address

"""
# WAP to ordered product and delivery product in amazon class 
# ---> by using class name
class Amazon:
    pname="Watch"
    price=2300
    cname="Amit" 
    caddr="Pune"
    def order_list(self):
        print(f"Product {Amazon.pname} is ordered and its price is {Amazon.price} ")
    def delivery_product(self):
        print(f"Customer {Amazon.cname} is ordered a product  and it is delivered on adreess {Amazon.caddr}")
a=Amazon()
a.order_list()
a.delivery_product()

"""


'''
# WP of accessing class variable inside method by object
# --> by using self
class Flipkart:
    pname="Ring"
    price=1500
    cname="Tej"
    add="Mumbai"
    def order_list(self):
        print(f"Product name is {self.pname} and its price is {self.price}")
    def deliver_To(self):
        print(f" Product delivered to customer {self.cname} on address {self.add} ")
f=Flipkart()
f.order_list()
f.deliver_To()
'''

"""
# calling through object self and modification done using classname
class University:
    college=['RV','PES','PSIT','VKIT']
    edate="22/05/2023"
    def check_usn(self):
        cname=eval(input("Enter college name: "))  # local variable
        if cname in self.college:
            print(f"USN is created for your name {cname} college and exam date is {self.edate}")
        else:
            print(f"USN is not created for {cname} college")
u=University()
University.edate="09/04/2025"
u.check_usn()

# iT WILL UPDATE THE DATA IN ACTUAL OUTPUT--->MODIFICATION BY CLASSNAME WILL AFFECT THE OUTPUT

"""

'''
# calling through object self and modification done using OBJECT
# ---> nOT AFFECT TO ACTUAL OUTPUT

class University:
    college=['RV','PES','PSIT','VKIT']
    edate="22/05/2023"
    def check_usn(self):
        cname=eval(input("Enter college name: "))  # local variable
        if cname in self.college:
            print(f"USN is created for your name {cname} college and exam date is {self.edate}")
        else:
            print(f"USN is not created for {cname} college")
u=University()
# University.edate="09/04/2025"
u.edate="08-APR-2025"
u.check_usn()
'''


"""
# calling through CLASSNAME and modification done using OBJECT
# --> WONT AFFECT ACTUAL DATE ...IT WILL NOT CONSIDERED MODIFIED DATE
class University:
    college=['RV','PES','PSIT','VKIT']
    edate="22/05/2023"
    def check_usn(self):
        cname=eval(input("Enter college name: "))  # local variable
        if cname in self.college:
            print(f"USN is created for your name {cname} college and exam date is {University.edate}")
        else:
            print(f"USN is not created for {cname} college")
u=University()
u.edate="09/04/2025"
u.check_usn()

"""




 # ************** CLASS METHOD ***************

"""
 --> Any method which is decorated with @classmethod decorator then is called as class method
 --> All class methods can be called by using classname or by creating object
 --> All class method first argument which is usually name as a cls is always pointing to the class name not object address
 --> It is bound to only class
 --> class method is useful in situation where we need to access or modify class-level attributes
 --> class method is an alternative way of creating constructor -- modifying class variable
 --> whenever we are calling with class name or by object no need to pass classname explicitly
 
 """

'''
class Sample:
    @classmethod
    def add(self):
        print("Im a  class method")
s=Sample()
s.add()
Sample.add()

'''



"""
class Sample:
    @classmethod
    def add(cls):
        print("Im a class method")
        print(cls)
Sample.add()
# output --> Im a class method
# <class '__main__.Sample'>

s=Sample()
s.add()
# output --> Im a class method
# <class '__main__.Sample'>
"""


'''
# WAP to access exam date on all colleges
class VTU:
    exam_date="23-05-2023"    # class variable
    @classmethod
    def college1(cls):                # cls=VTU
        print("Waiting for exam date ")
        print(f"Exam date is {VTU.exam_date}")

    @classmethod
    def college2(cls):
        print("Waiting for exam date")
        print(f"Exam date is {VTU.exam_date}")

    @classmethod
    def college3(cls):
        print("Waiting for exam date")
        print(f"Exam date is {VTU.exam_date}")
v=VTU()
v.college1()
v.college2()
v.college3()
'''


"""
# if we want to do modification any one of the or on;y particular method then we se class method  
# because it an alternative way of creating the constructor or object

# program to do modification in 2nd classmethod
class VTU:
    exam_date="23-05-2023"
    @classmethod
    def college1(cls):                # cls=VTU
        print("Waiting for exam date ")
        print(f"Exam date is {VTU.exam_date}")
    @classmethod
    def college2(cls):
        new_var=cls()
        new_var.exam_date="25-04-2025"
        # print("Waiting for exam date")
        print(f"Exam date is {new_var.exam_date}")
    @classmethod
    def college3(cls):
        print("Waiting for exam date")
        print(f"Exam date is {VTU.exam_date}")
v=VTU()
v.college1()
v.college2()
v.college3()
"""


'''
# WAP to print modified exam date on all college

class VTU:
    exam_date="23-05-2023"

    @classmethod
    def college1(cls):                # cls=VTU
        print("Waiting for exam date ")
        print(f"Exam date is {VTU.exam_date}")

    @classmethod
    def college2(cls):
        print("Waiting for exam date")
        print(f"Exam date is {VTU.exam_date}")

    @classmethod
    def college3(cls):
        print("Waiting for exam date")
        print(f"Exam date is {VTU.exam_date}")
v=VTU()
VTU.exam_date="25-APR-25"
v.college1()
v.college2()
v.college3()
'''

"""
class X:
    a=100     # class variable
    @classmethod
    def demo(cls):
        print("hii",cls.a)
    @classmethod
    def demo1(cls):
        q=cls()         # new_var=cls()
        q.a=500         # new_var.old_var=value
        print("hello",q.a)
y=X()
y.demo()
y.demo1()
"""



"""
# create a class Bank and declare all the bank name, bank address, IFSC, phno as a class variables and create a class method
# and print all the bank general details
class Bank:
    Bname="SBI"
    Baddr="katraj Branch"
    IFSC="SBIN0001234"
    phno=9876543210
    @classmethod
    def bank_details(cls):
        print("------------ BANK GENERAL DETAILS------------")
        print(f"Bank Name : {cls.Bname}" ,
              f"Bank Address : {cls.Baddr}" ,
              f"IFSC Code : {cls.IFSC} " ,
              f"Customer Mobile No : {cls.phno} ")
b=Bank()
# b.bank_details()
Bank.bank_details()
"""

"""
# ERROR
# Create python program that defines class called vehicle, The vehicle class should have follwing attribute
# : manufacturing date , model and year, all of which keeps track of the number of vehicles object that have been created

class Vehicle:
    def __init__(self,make,model,year,color):
        self.make=make
        self.model=model
        self.year=year
        self.color=color

    # @classmethod
    def details_v(self):
        print("********* VEHICLE DETAILS **********")
        print(f"Vehicle Manufacturer : {self.make} ",
              f"Vahicle model : {self.model} " ,
              f" Year : {self.year} " ,
              f"Vehicle Color : {self.color}")
    # @classmethod
    def display_details(cls):
        pass

v=Vehicle.display_details(self,"Honda" ,"Civic" ,2023, "gray")
v.details_v()
v=Vehicle("Honda","Civic","2022","Gray")
v.detail_v("Honda","Civic","2022","Gray")

"""

'''
# Through instance method
#  WAP to accept list from user when the method is called,
# 1'st index element in list if it is "string" then reverse the string then replace in same position and return
# else if it is an "integer" then ask for the user to add element into a list and returning updated list
# else reverse the list and return

class Datatype:
    def check_dtype(self,l):
        # data=eval(input("Enter data : "))
        if isinstance(l[1],str):
            l[1]=l[1][::-1]
        elif isinstance(l[1],int):
            data=eval(input("Enter element to add into existing list : "))
            l.append(data)
            return l
        else:
            return l[::-1]
d=Datatype()
print(d.check_dtype([100,"SQL",3.4j,[1,2,3]]))

'''






# *************************** STATIC METHOD ********************************
"""
--> Static method is a kind of method which is not associated with "classname" and "object"
--> It is an independent method,which is not mandatory to accept object(self) and ClassName(cls)
--> Static method will be decorated by @staticmethod
--> Static method will be similar to normal function
--> We can call static method by "class name or object", no need of passing "object or class name" explicitly
--> We can pass any argument but explicitly

syntax : 
         class ClassName:
                @staticmethod
                def func():
                ...
         className.func()   OR
         c=ClassName()
         c.func()
         
"""


'''
class Demo:
    @staticmethod
    def add():
        print("Im a static method")
# Accessing static method by object
d=Demo()
d.add()          # Im a static method
# Accessing static method by classname
Demo.add()       # Im a static method
'''

"""
class Calculator:
    # a=10
    # b=20
    @staticmethod
    def add(a,b):
        return a+b
    @staticmethod
    def sub(a,b):
        return a-b
    @staticmethod
    def mul(a,b):
        return a*b
    @staticmethod
    def div(a,b):
        return a/b
c=Calculator()
print(c.add(10,5))
print(c.sub(10,20))
print(c.mul(4,6))
print(c.div(20,2))
# modification
c.a=100          # through object
Calculator.b=200 # through classname
print(c.add(10,5))
# output ---> 15
# Because any modification done will not impact the static method Because It is not associated with class or object
"""

'''
class Student:
    @staticmethod
    def fun():
        print("Its a fun method")
s=Student()
s.fun()
Student.fun()
'''

"""
class CLG:
    @staticmethod
    def Student_Grade(score):
        if score>=90:
            return "A"
        elif score>=80:
            return "B"
        elif score >=60:
            return "C"
        else:
            return "F"
print(CLG.Student_Grade(55))
c=CLG()
print(c.Student_Grade(88))
"""

'''
class FUN:
    a=10
    b=20
    @staticmethod
    def Operation(a,b):
        return a+b
    @staticmethod
    def sub(a,b):
        return a-b
    @staticmethod
    def mul(a,b):
        return a*b
f=FUN()
f.a=400
f.b=500
print(f.Operation(3,4))
print(f.sub(2,1))
print(f.mul(4,5))
'''

"""
class GYM:
    tradmill="25km"
    @classmethod
    def MEN(cls):
        print(f"{cls.tradmill}")
    @staticmethod
    def Women(a):
        print(f"{a.tradmill}")
x=GYM()
x.MEN() # 25km
x.Women(x) # 25km
"""

# ***************** CONSTRUCTOR *************************
"""
--> Constructor is a special member of a class
--> In python, constructor is defined by mazic method __init__()
--> Constructor will get executed whenever we create an object or instance
--> Constructor are use to initialize or instantiate instance variable
    In simple worlds, Constructor is used to declare instance variable
--> We call constructor in 2 ways : 

    1 : Manually by calling ClassNAme
        SYNTAX : ClassName.__init__(object)
    
    2 : When we create object
        SYNTAX :  
        new_var_name=ClassName()  # --> Internally calling __init__()
        
        
--> Constructor we have 2 types : 
    1 : Default Constructor / predefined constructor : 
        When class doesnt consists of any constructor then default constructor will get created
        and we cant see and there nothing will present inside a constructor
        instance method is the best example of the predefined constructor
    
    2: User Defined Constructor :
       User Defined Constructor is nothing but the constructor will be created by the user and we can see and
       write the statement or pass any values to the constructor
       
       1 : Without Parameterized Constructor : 
           It is a constructor, which will not accept any argument
           values will be fixed ---> how many time we create object we will get same output for every object
          
       2 : With Parameterized Constructor :
           It is a constructor which will accept argument
           We change the values --> we create multiple object with different parameters
  
If we want to use local variable declare inside the constructor into the constructor itself then no need to use self but
If we want same local variable in another method then we have to use self otherwise it will throw nameError
               
"""





'''
# Example of Default Constructor :
class EMP:
    name="abhi"
    def details(self):
        print("Welcome to the company")
e=EMP()      # object creation __init__() internally executed, but nothing is present in that so NO output
e.details()  # Welcome to the company

'''


"""
# example on constructor without any argument
class Animal:
    def __init__(self):     # Constructor
        print("Welcome to zoo all of you")
    def sound(self):
        print("Dog says BowBow")
a=Animal()  # object creations internally __init__() will get executed
a.sound()
# Welcome to zoo all of you
# Dog says BowBow

# Calling constructor manually
Animal.__init__(a)   # Welcome to zoo all of you

"""


# ************* USER DEFINED CONSTRUCTOR ***********

'''
# WITHOUT ARGUMENT :
# Example 1 :
class Student:
    def __init__(self):
        print("WELCOME STUDENTS : ")

    def Sem_1st(self):
        print("We all are first sem students")
    def Sem_4th(self):
        print("We all are seniors")
s=Student()   # WELCOME STUDENTS :
s.Sem_1st()   # We all are first sem students
s.Sem_4th()   # We all are seniors

'''


"""
# Example 2 :
class ShowRoom:
    def __init__(self):
        print("Requesting all the staff members to login on sharp @9.30AM")
    def staff(self):
        print("We are the staff of the showroom")
    def manager(self):
        print("Im the manager of a showroom")
    def accounts(self):
        print("We are the Accountants")
s=ShowRoom()    # Requesting all the staff members to login on sharp @9.30AM
s.staff()       # We are the staff of the showroom
s.manager()     # Im the manager of a showroom
s.accounts()    # We are the Accountants

"""


'''
# Class examples -->
class Test:
    def __init__(self):
        print("Its a constructor class")

    def __init__(self):
        print("Class one")
t=Test()   # Class one
Test.__init__(t) # Class one

'''


"""
class Bank:
    def __init__(self):
        acc_num=12345678334
        acc_holder_name:"Rohit"
        IFSC_code="SBIN0005979"
        loc="Pune Deccan"
        balance=20000000
        print(f"My account number is{acc_num} and name is {acc_holder_name}"
              f"IFSC code is {IFSC_code} and Current location is {loc} and Total balance is{balance}")
b=Bank()
b1=Bank()

"""





# ***************** Constructor with return value ************************
"""
In the Constructor, we cant write "return" statement
Because-->
if we return a value, then a variable will have returned a value, by that variable we cant access any other instance method
so the reason a constructor should not consist of a return keyword

"""

'''
class Addition:
    def __init__(self):
        n1=eval(input("Enter number 1 : "))
        n2=eval(input("Enter number 2 : "))
        if isinstance(n1,int) and isinstance(n2,int):
            return n1+n2
        else:
            return "Numbers are not integers"
    def add(self):
        print("Addition of numbers")
a=Addition()
# TypeError: __init__() should return None, not 'int'
'''


"""
# ****** Constructor without argument and local variable *******

class SBI:
    def __init__(self):
        # local variables
        balance=0.0
        acct_name="Akash"
        acc_num=100108
        print(f"Dear Mr.{acct_name} your account number is {acc_num} with balance of RS.{balance}")
s1=SBI()
s2=SBI()
# Dear Mr.Akash your account number is 100108 with balance of RS.0.0
# Dear Mr.Akash your account number is 100108 with balance of RS.0.0

"""


'''
# **************** Constructor with argument **************

 --> Number of variables declared in __init__() method, 
     that much or same number of values we need to passed when we create an object
 --> Syntax :
            def __init__(self,v1,v2):
                pass
            ClassName(d1,d2)
 
'''

"""
class Details:
    def __init__(self,name,balance,add):
        acc_name=name
        acc_balance=balance
        acc_add=add
        print(f"My account name is {acc_name} and account balance is {acc_balance} and Account address is {acc_add}")
d=Details("Virat",23654654,"Delhi")
d1=Details("Naman",5854465,"Mumbai")

According to above example  a constructor will accept argument based on the argument it will display the details
"""

'''
# Example on accessing local variable of __init__ (constructor)on other instance method
class Car:
    def __init__(self):
        # Local variables
        name="Innova"
        model=2022
        price="RS.4000000"
    def features(self):
        print(f"Car {self.name} maodel {self.model} with price of {self.price} is having following features")
        print("*AC Car\n *6 seater\n *good milage")
c=Car()
c.features()
# Output --> AttributeError: 'Car' object has no attribute 'name'

# NOTE : 
--> According to above example a variable which is present in __init__ is a local variable, we 
    cant access inside any other method
--> Even if we cant return value and cant access
--> A variable which is declared in __init__ to be accessed in any other method, the we should declare 
    it as instance variable
'''




# ***************** Instance variable *************************
"""
--> A variable which is declare inside or within the constructor or  __init__() is call instance variable
--> Instance variables are purely associated with instance or object
--> We cant modify instance variable with class names
--> (WE can modify we will not get Error, the modification will not reflect in the instance variable)
--> Syntax : self.var_name=value
"""

'''
# Example : 
class Car:
    def __init__(self):
        # Local variables
        self.name="Innova"
        self.model=2022
        self.price="RS.4000000"
    def features(self):
        print(f"Car {self.name} maodel {self.model} with price of {self.price} is having following features")
        print("*AC Car\n *6 seater\n *good milage")
c=Car()
c.features()
'''


"""
# Example on declaring instance variable
class ICICI_bank:
    def __init__(self):
        self.bal=0.0
    def deposit(self,amt):
        self.bal+=amt
        print(f"Your available balance is Rs.{self.bal}")
i=ICICI_bank()
i.deposit(10000)
i.deposit(300000)
# Output --> Your available balance is Rs.10000.0
# Your available balance is Rs.310000.0
"""


'''
#  ************ Modifying instance variable by classname and object  ***********
class ICICI_Bank:
    def __init__(self):
        self.bal=0.0
    def deposit(self,amt):
        self.bal+=amt
        print(f"Your available balance is Rs.{self.bal}")
i=ICICI_Bank()
# modifying instance variable by object
# i.bal=2000
# i.deposit(1000)       # output --> Your available balance is Rs.3000

# modifying instance variable by classname
ICICI_Bank.bal=300
# ICICI_Bank.deposit(100)
i.deposit(200)          # output ---> Your available balance is Rs.200.0

'''

"""
# ********** Constructor with variable number of arguments
# --> If we pass more than declared variable values to __init__()
#     It will Throw error to avoid this we use *args

class Car:
    def __init__(self,brand,model,price,*args):
        print(f"{brand} brand with {model} price is {price}")
        print(f"Extra information about car is {args}")
c=Car("KIA","K7","RS15lakh","White","2021 engine")

"""



# *************** ASSIGNMENT **************

"""
# 1: WAP to give discount of 500rs for customer who shopped for more than 3000rs
# and they should be using credit card

class Customer:
    def __init__(self,name,amount,payment_mode):
        self.name=name
        self.amount=amount
        self.payment=payment_mode
        self.discount=0.0
        self.final_amt=amount
    def check_discount(self):
        if self.amount > 3000 and self.payment=="credit card":
            self.discount=500
            self.final_amt=self.amount - self.discount
            print("Eligible for discount")
        else:
            self.final_amt=self.amount
            print("Not eligible for discount")
    def display(self):
        print(f"\n Customer : {self.name}")
        print(f"Original amount : Rs.{self.amount}")
        if self.discount>0:
            print(f"Eligible for discount : Rs.{self.discount}")
        else:
            print("No discount")
        print(f"Final amount Rs.{self.final_amt}")

name=eval(input("Enter customer name : "))
amount=eval(input("Enter total shopping amount : "))
payment_mode=eval(input("Enter payment mode : "))
c=Customer(name,amount,payment_mode)
c.check_discount()
c.display()

"""


'''
#ERROR
# 2: WAP to accept list from user when the method is called 1st index element in list
# if it is string then reverse the string then replace in same position and return, else
# If it an "integer" then ask for user to add a element into a list and return the
# updated list else reverse the list and return

class Datatype:
    def check_dtype(self,l):
        if isinstance(l[1],str):
            l[1]=l[::-1]
        elif isinstance(l[1],int):
            data=eval(input("Enter element to add into existing list : "))
            l.append(data)
            return l
        else:
            return l[::-1]
d=Datatype()
print(d.check_dtype([100,'SQL',[1,2,3],3+4j]))
# print(d.check_dtype(['naman',12,5+6j,[3,2,1]]))

'''


"""
# ******************* METHOD OVERLOADING *******************
In python, we cant achieve method overloading, because python is dynamic programming language

Def : Developing a multiple methods using same name but variation in the argument list
      argument list is nothing but --> variation in the length of argument
                                   --> variation in datatype
                                   --> variation in the occurrence of data type
     In python, we can achieve method overloading partially by using "default argument"
"""


'''
class Sample:
    def add(self,a):
        print("Addition1")
        print(a)
    def add(self,a,b):
        print("addition2")
        print(a+b)
    def add(self,a,b,c):
        print("addition3")
        print(a+b+c)
s=Sample()
# s.add(10)             # TypeError: Sample.add() missing 2 required positional arguments: 'b' and 'c'
# s.add(10,20)         # TypeError: Sample.add() missing 1 required positional argument: 'c'
s.add(10,20,30)    # addition3 --> 60

'''

"""
# SOLUTION
class Sample:
    def add(self,a):
        print("addition1")
        print(a)
    def add(self,a,b):
        print("addition2")
        print(a+b)
    def add(self,a=0,b=0,c=0):
        print("addition3")
        print(a+b+c)
s=Sample()
s.add(10)
s.add(10,20)
s.add(10,20,30)
"""


'''
# ***************** CONSTRUCTOR OVERLOADING *****************
Def --> developing multiple constructors in the same class with variation in the argument list is called constructor 
        overloading
 '''

"""
class Dim:
    def __init__(self):
        print("Constructor 1")
    def __init__(self,a):
        print("Constructor 2")
    def __init__(self,a,b):
        print("Constructor 3")
d=Dim(10,20)     # Constructor 3
d1=Dim(10)       # TypeError: Dim.__init__() missing 1 required positional argument: 'b'

"""

'''
# SOLUTION
class Dim:
    def __init__(self):
        print("Constructor 1")
    def __init__(self,a):
        print("Constructor 2")
    def __init__(self,a=0,b=0):
        print("Constructor 3")
        print(a+b)
d=Dim(10,20)      # Constructor 3 30

'''


"""
# *********************** INHERITANCE *****************

Def : A class will inherit property from one class to another class is called inheritance
      OR
      A child class inherit property from parent class is called inheritance
Inheritance classified into 5 types:
    1: Single level inheritance
    2: Multi level inheritance
    3: Multiple inheritance
    4: Hierarchical inheritance
    5: Hybrid inheritance

"""


'''
# 1: single level inheritance : A single child class inherit property from single parent class is called single level inheritance
class parrent1:
    bal='3lakh'
    def house(self):
        print("Parent house")
class child1(parrent1):
    def study(self):
        print("Child im still studying")
c=child1()
print(c.bal)   # 3lakh
c.house()      # Parent house
c.study()      # Child im still studying

'''


"""
# Multilevel inheritance : A child class inherit property from its parent class and inter parent class inherit property 
                           from his parent class is called multi level inheritance
class Grandpa:
    def land(self):
        print("Agricultural land")
# print(dir(Grandpa))
class Father(Grandpa):
    def car(self):
        print("My car")
# print(dir(Father))

class Son(Father):
    def loan(self):
        print("Lot of loan")
# print(dir(Father))
s=Son()
s.loan()
s.car()
s.land()

"""

"""
class University:
    USN="1PY12012023"
class College(University):
    def exam(self):
        print("Lab Exam")
    def internal(self):
        print("Internal exam")
class Student(College):
    def assignment(self):
        print("Copying assignment last moment")
s=Student()
print(s.USN)   # 1PY12012023
s.exam()       # Lab Exam
s.internal()   # Internal exam
s.assignment() # Copying assignment last moment

"""

"""
# Multiple Inheritance : A single chile class inherit property from multiple  parent classes is called multiple inheritance

# Example : 1
class Parent1:
    def gold(self):
        print("10 kg gold")
class Parent2:
    def silver(self):
        print("20 kg silver")
class Child(Parent1,Parent2):
    def gold_silver(self):
        print("Gold and silver")
c=Child()
print(dir(Child))     # ['gold', 'gold_silver', 'silver']
c.gold()
c.silver()
c.gold_silver()


# Example : 2
class Restaurant:
    def food(self):
        print("Food Packing")
class Delivery:
    def location(self):
        print("Delivery Location")
class Customer(Restaurant,Delivery):
    def Waiting(self):
        print("Waiting for eating food")
c=Customer()
c.food()       # Food Packing
c.location()   # Delivery Location
c.Waiting()    # Waiting for eating food

"""


'''
# 4 : Hierarchical Inheritance : A multiple child class inherit properties from single parent class is called hierarchical inheritance

# Example : 
class Parent:
    def home(self):
        print("Parent home")
class Child1(Parent):
    age=18
print(dir(Child1))    # ['age', 'home']
c=Child1()
print(c.age)       # 18
c.home()           # Parent home

class Child2(Parent):
    def job(self):
        print("Searching for job")
print(dir(Child2))    # ['home', 'job']
c1=Child2()
c1.job()      # Searching for job
c1.home()     # Parent home
'''


"""
# Hybrid inheritance : A combination of 2 or more inheritance is called hybrid inheritance

class A:
    a=10
class B(A):
    b=20
class C(A):
    c=30
class D(B,C):
    d=40
# Single level inheritance
d=D()
print(d.b)  # 20
print(d.d)  # 40

# Multilevel inheritance
d1=D()
print(d1.a)  # 10
print(d1.b)  # 20
print(d1.d)  # 40

# Multiple Inheritance
d2=D()
print(d2.a)  # 10
print(d2.b)  # 20
print(d2.d)  # 40

# Hierarchical Inheritance
c=C()
print(c.a)  # 10
print(c.c)  # 30

b=B()
print(b.a)  # 10
print(b.b)  # 20

"""


'''
# Example on hierarchical inheritance

class RBI:
    def money_back(self):
        print("Amount will be double if u fixed for 5 years")
class ICICI(RBI):
    def FD_amount(self):
        print("Return of interest is 7.5%")
class PostOffice(RBI):
    def saving_scheme(self):
        print("Save money")
p=PostOffice()
p.money_back()     # Amount will be double if u fixed for 5 years
p.saving_scheme()  # Save money

i=ICICI()
i.money_back()  # Amount will be double if u fixed for 5 years
i.FD_amount()   # Return of interest is 7.5%

'''


"""
# ***************** Method Overriding OR  Method Chaining  ***********************

--> Developing a method in subclass with the same name and signature(variables/arguments) in superclass,
    but different implementation in subclass is called method overriding
--> When we do method overriding, we will get subclass implementation, that is overridden implementation
--> When we want subclass implementation along with superclass implementation then we use super() that is called "method chaining"
--> Syntax :     super().method_name()



******************** Constructor chaining OR Constructor overriding ******************

--> Calling subclass constructor along with superclass constructor then we use super(), that is called "Constructor chaining"
--> Syntax :   super().__init__()
--> In constructor chaining, subclass(child) is the responsible to full-fill the superclass(parent) class constructor
--> It means, if parent class constructor is accepting any argument then, in child class we need to pass the argument and 
    call the constructor

 

*********************  super () ***************************

--> super() calling statement will be used only in the inheritance concept
--> super() is used to call super class property / member inside the sub class

 """

'''
# Example : Variable overriding
a=10
b=20
print(a)  # 10
a=200
print(a)  # 200
    

# Example : Function overriding
def add():
    print("Addition 1")
def add():
    print("Addition 2")
add()   # Addition 2

'''



"""
# Example on class variable overriding
class OLA_bike:      # super/base/parent class
    price ="1.5lac"
    def features(self):
        print("Good Electrical Vehicle")
class Dealer1(OLA_bike):      # sub/derived/child class
    price="1.55lac"
    def red_color(self):
        print("Red color bike")
d=Dealer1()
print(f"Price of bike is {d.price}")   # Price of bike is 1.55lac
d.red_color()         # Red color bike
"""



'''
# Example on class variable overriding and also modification
class Demo:
    a=10
class Sample(Demo):
    a=20
s=Sample()
# before modification
print(s.a)     # 20
# After modification
s.a=30
print(s.a)     # 30
'''



"""
# Example on method overriding
class Test:
    def fun(self):
        print("Test class fun method")
class Test1(Test):
    def fun(self):
        print("Test1 class fun method")
t=Test1()
t.fun()    # Test1 class fun method

"""



'''
# Example on method chaining
class Test:
    def fun(self):
        print("Test class fun method")
class Test1(Test):
    def fun(self):
        super().fun()
        print("Test1 class fun method")
t=Test1()
t.fun()
# output --> Test class fun method
# Test1 class fun method

'''


"""
# Example on method overriding but different signature in subclass( We get error)
class Dim:
    def add(self):
        print("Addition 1")
class Sim:
    def add(self):
        print("Addition 2")
s=Sim()
s.add()    # Addition 2
Sim.add()  # TypeError: Sim.add() missing 1 required positional argument: 'self'

"""


'''
# Example on constructor overriding
class Sample:
    def __init__(self):
        print("I am a parent constructor")
class Simple(Sample):
    def __init__(self):
        print("I am a child constructor")
s=Simple()   # I am a child constructor

'''


"""
# Example on constructor chaining
class Sample:
    def __init__(self):
        print("I am a parent constructor")
class Simple(Sample):
    def __init__(self):
        super().__init__()
        print("I am a child class constructor")
s=Simple()
# OUTPUT --> I am a parent constructor
# I am a child class constructor

"""


# ********************** Example of method overriding  ***********************

'''
# Example 1: Before without super()
class Test:
    def spam(self):
        print("Hello")
class Best(Test):
    def spam(self):
        print("Bye")
b=Best()
b.spam()
# Output --> Bye
'''


"""
# with super() function
class Test:
    def spam(self):
        print("Hello")
class Best(Test):
    def spam(self):
        super().spam()
        print("bye")
b=Best()
b.spam()
# output --> Hello
# bye

"""



"""
# Example 2 :
class Sample:
    def __init__(self):
        print("Its a constructor class")
class Demo(Sample):
    def __init__(self):
        super().__init__()
        print("Its a demo class")
d=Demo()
# output --> Its a constructor class
# Its a demo class

"""



"""
# Example 3 :

class Bank:
    def __init__(self,cname,branch,IFSC,location):
        self.cname=cname
        self.branch=branch
        self.IFSC=IFSC
        self.location=location
    def Customer_detaile(self):
        print(f"Customer name is {self.cname} and bank branch name is {self.branch} and bank IFSC code is {self.IFSC} and bank location is {self.location}")
class ICICI_Bank(Bank):
    def __init__(self,pan_card_no,adhar_no):
        super().__init__(cname="Naman",branch="Delhi",IFSC="SBIN9999",location="Metro")
        self.pan_card_no=pan_card_no
        self.adhar_no=adhar_no
    def customer_verification(self):
        print(f"Customer pan card number is {self.pan_card_no} and Adhar number is {self.adhar_no}")
i=ICICI_Bank("PQLNY4567K",1234567876)
i.Customer_detaile()
i.customer_verification()

# output --> Customer name is Naman and bank branch name is Delhi and bank IFSC code is SBIN9999 and bank location is Metro
# Customer pan card number is PQLNY4567K and Adhar number is 1234567876



 # *********** OR ***************

class Bank:
     def __init__(self,cname,branch,IFSC,location):
         self.cname=cname
         self.branch=branch
         self.IFSC=IFSC
         self.location=location
     def Customer_details(self):
         print(f"Customer name is {self.cname} and bank branch name is {self.branch} and bank IFSC code is {self.IFSC} and bank location is {self.location}")
class ICICI_Bank(Bank):
    def __init__(self,cname,branch,IFSC,location,pan_no,adhar_no):
        super().__init__(cname,branch,IFSC,location)
        self.pan_no=pan_no
        self.adhar_no=adhar_no
    def Customer_verification(self):
        print(f"Customer pan card number is {self.pan_no} and Adhar number is {self.adhar_no}")
i=ICICI_Bank("Abhi","Deccan","ICICI1234j","Pune","PFSHJ6789L",9876543213)
i.Customer_details()
i.Customer_verification()
# output --> Customer name is Abhi and bank branch name is Deccan and bank IFSC code is ICICI1234j and bank location is Pune
# Customer pan card number is PFSHJ6789L and Adhar number is 9876543213

"""


'''
# ********** Constructor chaining with argument ***************
class Flipkart:
    def __init__(self,pname,price):
        self.pname=pname
        self.price=price
    def order(self):
        print(f"Ordered product name is {self.pname} with price {self.price}")
class Ekart(Flipkart):
    def __init__(self,pname,dboy):
        super().__init__(pname,3000)
        print(f"The product {pname} will delivered by {dboy}")
        # self.order()
e=Ekart("Watch","Amit")
e.order()

# output --> The product Watch will delivered by Amit
# Ordered product name is Watch with price 3000
# Ordered product name is Watch with price 3000

# ** When ever super()  is calling parent class method  or constructor, child class is the responsible to full fill the argument of super class method or constructor

'''


"""
class Grandpa:
    def land(self):
        print("Grandpas land")
class Father(Grandpa):
    def plot(self):
        print("Fathers gift")
class Child(Father):
    def bike(self):
        print("I have a bike")
c=Child()
c.land()   # Grandpas land
c.plot()   # Fathers gift
c.bike()   # I have a bike

print()

class Grandpa:
    def plot(self):
        print("Grandpas land")
class Father(Grandpa):
    def plot(self):
        super().plot()
        print("Fathers gift")
class Child(Father):
    def bike(self):
        print("I have a bike")
c=Child()
c.plot()   # Grandpas land Fathers gift
c.bike()   # I have a bike

"""


'''
class Grandpa:
    def __init__(self,land):
        self.land=land
class Father(Grandpa):
    def __init__(self,car,price):
        super().__init__(land=10)
        self.car=car
        self.price=price
        print(f"My car name is {self.car} and total price is {self.price} and total land taken from grandpa is {self.land}")
class Child(Father):
    def party(self):
        print("Lets party")
c=Child("BMW",2000000)
c.party()

# Output --> My car name is BMW and total price is 2000000 and total land taken from grandpa is 10
# Lets party

'''


"""
class Flipkart:
    def __init__(self,item,total_product):
        self.item=item
        self.total_product=total_product
class Amazon(Flipkart):
    def __init__(self,item,total_product,price,location):
        super().__init__(item="phone",total_product=10)   # way 1
        super().__init__(item,total_product)    # way 2
        self.price=price
        self.location=location
        print(f"My Total amount is {self.price} and current location is {self.location}")
        print(f"My item name is {self.item} and total number of products are {self.total_product}")
class Ekwart(Amazon):
    def __init__(self,item_color):
        super().__init__(item="Phone",total_product=10,price=1000000,location="Pune")
        self.color=item_color
        print(f"My product color is {self.color}")
e=Ekwart("Black")
# Output --> My Total amount is 1000000 and current location is Pune
# My item name is Phone and total number of products are 10
# My product color is Black
"""






# ***************** Multiple Inheritance ********************************


# MRO : Method Resolution Order

'''
# simple multiple inheritance

class Restaurant:
    def food(self):
        print("I want Pizza")
class Delivery:
    def location(self):
        print("Current location is deccan")
class Student(Restaurant,Delivery):
    def Recieve(self):
        print("I receive order")
s=Student()
s.food()
s.location()
s.Recieve()

# output --> I want Pizza
# Current location is deccan
# I receive order
'''


"""
# example : method overriding
class P1:
    def M1(self):
        print("Parent Method 1")
class P2:
    def M2(self):
        print("Parent Method 2")
class child(P1,P2):
    def demo(self):
        print("Demo Method")
c=child()
print(child.__mro__)    # Display the execution flow of the code
c.demo()
c.M1()
c.M2()

# output --> Demo Method
# Parent Method 1
# Parent Method 2

"""



'''
# Example : Class variable
class X:
    a=10
    b=20
class Y:
    c=100
    d=500
    a=444
class Z(X,Y):
    e=10
    d=45
    b=56
z=Z()
print(z.a)   # 10
print(z.b)   # 56
print(z.d)   # 45
print(z.c)   # 100
# print(z.y)  # AttributeError: 'Z' object has no attribute 'y'

'''


"""
# Exampl 4 : constructor
class Pyspider:
    def __init__(self,stud_name,course_name):
        self.name=stud_name
        self.c=course_name
        print(f"My name is {self.name} and course name is {self.c}")
class Data_science:
    def __init__(self,fee,branch_name):
        self.fee=fee
        self.branch=branch_name
        print(f"Total fee structure  is {self.fee} and branch address is {self.branch}")
class Student(Pyspider,Data_science):
    def __init__(self,Interview_no ,grooming_no):
        Pyspider.__init__(self,"abhi","pythonfullstack")
        Data_science.__init__(self,40000,"Deccan")
        self.i=Interview_no
        self.g=grooming_no
        print(f"Total interview given are {self.i} and Total grooming session attained {self.g}")
s=Student(2,1)

"""


'''
# Example 5 :
class Test:
    def __init__(self):
        print("Test class")
class Sample:
    def __init__(self):
        print("Sample class")
class Use(Test,Sample):
    def spam(self):
        print("Use class")
u=Use()
u.spam()
# output --> Test class
# Use class
'''



"""
# Hierarchical inheritance : Multiple child class will inherit the properties from single parent class

class Dad:
    def land(self):
        print("Dad's land")
class Child1(Dad):
    def Silver(self):
        print("Silver gift from dad")
class Child2(Dad):
    def gold(self):
        print("Gold gift from dad")
c1=Child1()
c1.land()    # Dad's land
c1.Silver()  # Silver gift from dad
print()
c2=Child2()
c2.land()   # Dad's land
c2.gold()   # Gold gift from dad
"""



"""
class Animal:
    def sounds(self):
        print("Sounds of Animals")
class Dog(Animal):
    def Dog_sound(self):
        print("Dog sounds bhow-bhow")
class Cat(Animal):
    def Cat_sound(self):
        print("Cat sounds meow-meow")
d=Dog()
d.sounds()
d.Dog_sound()

c=Cat()
c.sounds()
c.Cat_sound()
"""




'''


# **********************        Method Overriding in Multiple Inheritance     **************************


MRO ------> METHOD RESOLUTION ORDER
--> Method Overriding in Multiple Inheritance MRO will take place
--> MRO is the order followed to loop up for attribute or member in classes
--> In multiple inheritance, MRO will take place from left to right
--> To display its attribute we should write "ClassName.__mro__"
--> This mro process will happens internally,

NOTE : 

The MRO defines a consistent order for method lookup to resolve potential conflicts that may aries when multiple parent
classes define methods with  the same name. 
This order ensures that the methods are invoked in a predictable and unambiguous manner.

NOTE : 
    --> Each and every class will inherit from "object" class, "Object Class" is the super most class in python
    --> What ever we are search any method it will search in its class, if its not found then it will search in object class,
        if its not able to find even in object class then it will throw "AttributeError".    
'''


"""
# ****************** Hybrid Inheritance ****************
class Animal:
    def sound(self):
        print("Animals sound")
class Dog(Animal):
    def Bark(self):
        print("Dog barks")
class Cat(Animal):
    def Meow(self):
        print("Cat Meows")
class Pet(Dog,Cat):
    def Pet_sound(self):
        print("Different pets different sounds")
p=Pet()
p.sound()
p.Bark()
p.Meow()
p.Pet_sound()

# output --> Animals sound
# Dog barks
# Cat Meows
# Different pets different sounds

"""


'''
# ************** Composition  OR   HAS a Relationship ***************


Without inheriting the properties we can access properties of one class into another class by creating object or 
# by using class name

class Python:
    def subject1(self):
        print("Python subject")
class Java:
    def subject2(self):
        p=Python()      # new_var=classname()
        p.subject1()    # new_var.method_name()
        print("Java subject")
j=Java()
j.subject2()
#  output --> Python subject
# Java subject

print()


class Python:
    fee=40000
    def subject1(self):
        print("Python subject")
class Java:
    def subject2(self):
        p=Python()
        p.subject1()
        print(p.fee)
        print("Java subject")
j=Java()
j.subject2()
# Python subject
# 40000
# Java subject

'''

"""
class Test:
    def __init__(self,Ename,sal,id):
        self.name=Ename
        self.sal=sali
        self.id=id
        print(f"My name is {self.name} and salary is {self.sal} and My employee is {self.id}")
class Test2:
    def __init__(self,cname,total_emp):
        self.y=Test("Abhi",30000,101)
        self.c=cname
        self.t=total_emp
        print(f"Company name is {self.c} and total employees in company are {self.t}")
t1=Test2("lenzy",250)
# My name is Abhi and salary is 30000 and My employee is is 101
# Company name is lenzy and total employees in company are 250
"""


'''
# MRO Error
class A:
    pass
class B(A):
    pass
class C(B):
    pass
class D(B,C):
    def spam(self):
        print("MRO Error")
d=D()
d.spam()
# TypeError: Cannot create a consistent method resolution
# order (MRO) for bases B, C
'''


"""
class A:
    pass
class B(A):
    pass
class C(B):
    pass
class D(A,C):
    def spam(self):
        print("MRO Error")
d=D()
d.spam()
# TypeError: Cannot create a consistent method resolution
# order (MRO) for bases A, C
"""


"""
# Example of multiple inheritance with method overriding

class Parent1:
    def demo(self):
        print("Parent 1")
class Parent2:
    def demo(self):
        print("Parent 2")
class Child(Parent1,Parent2):
    def spam(self):
        print("Child")
c=Child()
c.spam()   # Child
c.demo()   # Parent 1
print(Child.__mro__)
# (<class '__main__.Child'>, <class '__main__.Parent1'>, <class '__main__.Parent2'>, <class 'object'>)
"""


"""
# all 3 class have same method
class Parent1:
    def demo(self):
        print("1st Parent class")
class Parent2:
    def demo(self):
        print("2nd Parent class")
class child(Parent1,Parent2):
    def demo(self):
        print("Child class")
c=child()
c.demo()   # Child class

"""

"""
# all 3 class have same method
class Parent1:
    def demo(self):
        super().demo()
        print("1st Parent class")
class Parent2:
    def demo(self):
        print("2nd Parent class")
class child(Parent1,Parent2):
    def demo(self):
        super().demo()
        print("Child class")
c=child()
c.demo()   # Child class
# 2nd Parent class
# 1st Parent class
# Child class
"""



'''
class Vehicle:
    def __init__(self,brand,color):
        self.brand=brand
        self.color=color
    def display(self):
        print(f"The brand is {self.brand} and vehicle color is {self.color}")
class Car(Vehicle):
    def __init__(self,brand,color,model):
        self.model=model
        super().__init__(brand,color)
    def display(self):
        super().display()
        print(f"car model is {self.model}")
c=Car("KIA","Black","K=22")
c.display()
# The brand is KIA and vehicle color is Black
# car model is K=22
'''





# Cyclic inheritance --> inheritance not support in python because it not support to create object
# so without creating object we cant access data
'''
Polymorphism -->  An object showing different behavior at different stages of life cycle
 --
                  Having 2 types :
                    1: Compile time polymorphism--> Method Overloading
                    2: Run time polymorphism    --> Method Overriding
Question on : Operator Loading : We can achieve operator overloading in python by using Mazic methods  but not in java
'''




"""

 *************************** ABSTRACTION *******************************************************
 
 Abstraction --> Hiding the complexity of the feature showing only the required info to the end user
 --> Hiding the complexity of the feature and display only the required things or properties to the end user is called Abstraction
 Example : msg , ATM
 
 --> Declaring all the features in abstract class with abstract method decorator, 
     we should import abc module with ABC class and @abstractmethod
 --> For all the abstract methods we should give implementation in base class
 --> If single abstract method is there if we dont implement then throw error
 --> For all the abstract method in abstract class, only pass/... should be present
 --> For making abstract class we should import abstract base class (abc) module and ABC is a class name
 --> abc is a module and ABC is a classname to make any class as a abstract class we should just inherit from ABC

from abc import ABC,abstractmethod

abc --> module/file
ABC --> ClassName
@abstractmethod --> decorator

"""
# *************************** ABSTRACTION *******************************************************


'''
 defination -->      When we dont know about implementation such type of partial  class we call it as abstract class  
1: Abstract Class :  if it consist of both ABC class name and @abstractmethod abstract method 

--> A class will consist of both abstract method and also concrete method
--> We cant create object for abstract class 
--> also we cant use constructor in abstract class because we cant create object
--> For abstract method we give implementation in subclass
--> A class where we can give implementation of abstract method is call implementation class or child class or subclass
--> abstract method same signature or parameter should be overridden in subclass
--> Abstraction can be achieved through inheritance and method overriding 
Syntax :    class Sample(ABC):
                @abstractmethod
                def demo(self):
                pass
 
2: Abstract Method : It consist of only @abstractmethod and we have to do declaration in abstract method
                   : When we dont know about implementation but still we are declaring the method 

--> Any method which is having only declaration but no implementation or no definition is called as abstract method
--> Syntax : @abstractmethod
             def add(self):
                pass
                
--> A class consist of pure abstract method is called as interface(we dont have any concept os interface in python)



3: Concrete Class : We can use both abstract class and abstract method (i.e declaration and implementation/printing statement ) 

4: Concrete Method : A method which is having declaration as well as implementation is called concrete method


'''
# from abc import ABC,abstractmethod

'''
# abstract class
class Sample(ABC):
    @abstractmethod
    def subject(self):
        pass
# Concret class
class Sample:
    def spam(self):  # Concrete method
        print("Spam method")
'''


"""
#  CASE 1: For abstract class we cant create object it will show " TypeError "
#            It contains abstract class(ABC) as well as abstractmethod(@abstractmethod)

from abc import ABC,abstractmethod
class Student(ABC):
    @abstractmethod
    def  subject(self):
        print("First Day Class")
t=Student()
t.subject()  # TypeError: Can't instantiate abstract class Student without an implementation for abstract method 'subject'
"""


'''
# CASE 2:  If we are not inheriting abstract class (ABC), then we create object and 
            it will give the output/it will act like normal method

from abc import ABC,abstractmethod
class Student:
    @abstractmethod
    def  subject(self):
        print("First Day Class")
s=Student()
s.subject()   # First Day Class

'''


"""
#  CASE 3 : It consist of abstract class(ABC) but not abstract method(@abstractmethod)  --> it will give output

from abc import ABC,abstractmethod
class Student(ABC):
    def  subject(self):
        print("First Day Class")
s=Student()
s.subject()   # First Day Class
"""


'''
#  CASE 4 : In case 4 , we are not inheriting abstract class (ABC) and also not using Abstract method -> 
            it act like a normal class
from abc import ABC,abstractmethod
class Student:
    def  subject(self):
        print("First Day Class")
s=Student()
s.subject()   # First Day Class
'''


'''
from abc import ABC,abstractmethod
class Pyspider(ABC):   # Parent class
    @abstractmethod
    def course(self):
        pass
    @abstractmethod
    def Fee(self):
        pass
    @abstractmethod
    def Location(self):
        pass
class Information(Pyspider): # Child class
    def course(self):
        print("I am selecting Python Full Stack ")
    def Fee(self):
        print("Total Fee structure is 45000")
    def Location(self):
        print("Location is Deccan")
i=Information()
i.course()
i.Fee()
i.Location()
# I am selecting Python Full Stack
# Total Fee structure is 45000
# Location is Deccan

'''



"""
from abc import ABC,abstractmethod
class ICICI_Bank(ABC):
    @abstractmethod
    def balance(self):
        pass
    @abstractmethod
    def deposit(self):
        pass
    @abstractmethod
    def withdrawal(self):
        pass
class ATM(ICICI_Bank):
    def balance(self):
        print("I have 1cr balance")
    def deposit(self,amount):
        print(f"Total amount deposited is {amount}")
    def withdrawal(self,amount):
        print(f"Total withdrawal amount will be {amount}")
a=ATM()
a.balance()
a.deposit(5000)
a.withdrawal(3000)
# I have 1cr balance
# Total amount deposited is 5000
# Total withdrawal amount will be 3000

"""


'''
from abc import ABC,abstractmethod
class ICICI_Bank(ABC):
    @abstractmethod
    def balance(self):   # declaration
        pass
    @abstractmethod
    def deposit(self):
        pass
    @abstractmethod
    def withdrawal(self):
        pass
class ATM(ICICI_Bank):
    def __init__(self,cname,balance):
        self.cname=cname
        self.balance=balance
    def balance(self):
        print(f"Customer name is {self.cname} and Total balance available in customer account is {self.balance}")
    def deposit(self,amount):
        self.balance=self.balance+amount
        print(f"Deposited amount is {amount} and after depositing total balance will be{self.balance}")
    def withdrawal(self,amount):
        self.balance=self.balance-amount
        print(f"Withdrawal amount is {amount} and after withdrawal remaining balance will be{self.balance}")
a=ATM("Amit",50000)
a.balance()

a.deposit(15000)
a.withdrawal(10000)
'''


# Example 1 :

'''
from abc import ABC,abstractmethod
class Test(ABC):
    @abstractmethod
    def Subject1(self):
        pass
    @abstractmethod
    def Subject2(self):
        pass
    @abstractmethod
    def Subject3(self):
        pass
class Test2(Test):
    def Subject1(self):
        print("First subject is Python")
    def Subject2(self):
        print("Second subject is SQL")
    def Subject3(self):
        print("Third subject is Selenium")
t=Test2()
t.Subject1()
t.Subject2()
t.Subject3()
# output --> First subject is Python
# Second subject is SQL
# Third subject is Selenium

'''



# Example 2 :
"""
from abc import ABC,abstractmethod
class Bank(ABC):
    @abstractmethod
    def Balance(self):
        pass
    @abstractmethod
    def Deposit(self,amount):
        pass
    @abstractmethod
    def Withdrawal(self,amount):
        pass
class ATM(Bank):
    def __init__(self,cname,balance):
        self.cname=cname
        self.bal=balance
        
    def Balance(self):
        print(f"Total balance in my account is {self.bal}")
    def Deposit(self,amount):
        self.bal=self.bal+amount
        print(f"I want to deposit Rs{amount} and after depositing total balance will be{self.bal}")
    def Withdrawal(self,amount):
        self.bal=self.bal-amount
        print(f"I want to withdraw amount Rs{amount} and after withdrawing amount available balance is {self.bal}")
a=ATM("Amit",50000000)
a.Balance()
a.Deposit(75000)
a.Withdrawal(35000)

"""



"""
# Book a movie ticket

from abc import ABC,abstractmethod
class Ticket(ABC):
    @abstractmethod
    def select_movie(self):
        pass
    @abstractmethod
    def select_seats(self):
        pass
    @abstractmethod
    def make_payment(self):
        pass
    @abstractmethod
    def get_ticket(self):
        pass
# Concrete class
class Movie(Ticket):
    def __init__(self):
        self.movie=None
"""

'''
# ************************  POLYMORPHISM ********************************

def --> Many + Forms
        An object showing different behavior at different stages of its life cycle is called as Polymorphism
    --> Method overloading and method overriding are the examples of Polymorphism
    --> In python, we can achieve method overriding but we cant achieve method overloading 

'''




# *********************************** ENCAPSULATION  *****************************************************
"""
Def --> Encapsulation refer to the binding a data and code together into a single unit is called as encapsulation
    --> Declaring a member of a class with private and restrict the access outside the class, 
        provide the class indirectly by using getters and setters is called as encapsulation 
    --> In python we cant achieve 100% encapsulation
    --> In python we have 3 types of access specifiers 
        1 : public
        2: private
        3: protected

1: Public access specifier --> Any member(variable or method) without any prefix(_/ underscore) then it is called as a public access specifier
                           --> It can be access anywhere within the class and outside the class also
                           --> Example : var_name , def add()
                           
                           
2: Private access specifier --> Any member which is starting or prefixed with double underscore (__) then the it called as private access specifier
                            --> Example : __varname , def __display()
                            --> If we want to access any private variable the we have to follow following format                    
                                obj.ClassName__variablename  (or)
                                ClassName._ClassName__varibalename                        
 
 
3: Protected access specifier --> Any member starting or prefixed with single underscore(_) the it is called as protected access specifier
                              --> _variablename , def _add()
                              
"""




# 1: Public access specifier

"""
class Test:
    pin=1234
    def display(self):
        print("It is a pincode")
t=Test()
print(t.pin)   #1234
t.display()    # It is a pincode
"""



'''
# Example 1 :
class Employee:
    def __init__(self,name,pay):
        self.name=name
        self.pay=pay
    def display(self):
        print("In display")
e=Employee("Abhi",2000)
print(e.name)    # Abhi
print(e.pay)     # 2000
e.display()      # In display

'''


# 1: Private access specifier :

"""
# example 1 :
2nd Parent class
1st Parent class
Child class
class Employee:
    def __init__(self,name,pay):
        self.__name=name
        self.__pay=pay
    def display(self):
        print("display method")
e=Employee("Naman",3000)
print(e.__dict__)     # {'_Employee__name': 'Naman', '_Employee__pay': 3000}
# print(e.__name)
# AttributeError: 'Employee' object has no attribute '__name' -> because by default it will be written as __Employee__name so
print(e._Employee__name)   # syntax --> _ClassName__variable_name
# Naman  ---> we will get this output but it is not correct because we are not knowing so it is encapsulated

"""

'''
# Example 2 :

class Hiii:
    __name="Ravi"
    def spam(self):
        print("Spam method")
        print(self.__name)
h=Hiii()               # Spam method
h.spam()               # Ravi
print(Hiii.__dict__)     # _ClassName__variable_name
# print(h.__name) # AttributeError
print(h._Hiii__name)     # Ravi
print(Hiii._Hiii__name)  # Ravi

'''


"""
class Bank:
    __name="xyz"
    def __init__(self,name,sal):
        self.__name=name
        self.__sal=sal
    def getter(self):
        return self.__name,self.__sal
    def setter(self,name,sal):
        self.__name=name
        self.__sal=sal
b=Bank("Amit",35000)
print(b.getter())                 # ('Amit', 35000)
b.setter("Rohan",50000)
print(b.getter())                 # ('Rohan', 50000)
print(b._Bank__name)    # Rohan    # object._ClassName__var_name
# print(Bank._Bank__name)  # XYZ # AttributeError: type object 'Bank' has no attribute '_Bank__name'    # ClassName._ClassName__var_name
"""







# 3 : Protected access specifier :  In protected access specifier --> we can access the protected variables and method outside the class
#                                   we can do modification outside the class

'''
# Example 1 :
class Employee:
    _pin=411024
    def _display(self):
        print("Display protected method")
e=Employee()
print(e._pin)    # 411024
e._pin=322443
print(e._pin)    # 322443
'''


"""
# Example 2 :
class Emp:
    def __init__(self,name,pay):
        self._name=name
        self._pay=pay
    def display(self):
        print("Protected display method")
e=Emp("Amit", 5000)
# print(e.name)        # AttributeError: 'Emp' object has no attribute 'name' because its in _name
print(e.__dict__)      # {'_name': 'Amit', '_pay': 5000}
print(e._name)         # Amit

"""
# Example 3:

"""
class Bank:
    def __init__(self,name,sal):
        self._name=name
        self._sal=sal
    def getter(self):
        return self._name,self._sal
    def setter(self,name,sal):
        self._name=name
        self._sal=sal
    # def deleter(self):
    #     del self._name,self._sal
b=Bank("Vikas",25000)
print(b.getter())
b.setter("Mahii",10000)
print(b.getter())
# b.deleter()
print(b.getter())
"""

'''
Here we got to know the attribute name but actually we should not access outside the class, 
so thats why in python, we cant achieve complete encapsulation that it is in _var format then it is a protected.
we cant access
'''



"""
NOTE --> The proper example of Encapsulation by using getters() and setters() methods
        No rule of getters() and setters() we can write any name, but as per standard we use these names
"""


#  ***************************************    getters() and setters()   *********************************************

"""
# Example 1 : 

class Emp:
    _pin=3245
    def _display(self):
        print(" Protected Display method")
    def getters(self):
        return self._pin
    def setters(self,pin):
        self._pin=pin
e=Emp()
pin=e.getters()
print(pin)         # 3245
e.setters(4567)
pin=e.getters()
print(pin)        # 4567

"""




'''
#  Example 2 :   Error
class Emp:
    def __init__(self,name,pay):
        self._name=name
        self._pay=pay
    def get_name(self):    # similar to getters()
        return self._name
    def get_pay(self):     # similar to getters()
        return self._pay
    def set_name(self,name): # similar to setters()
        self._name=name
    def set_pay(self,pay):   # similar to setters()
        self._pay=pay
e=Emp("Abhi",5000)
print(e.get_name())   # Abhi -->  accessing protected variable from outside the class indirectly
print(e.get_pay())    # 5000
e.set_name("Amit")
print(e.get_name())   # Amit
'''








# ************************************   ENCAPSULATION   ***************************************


"""
class Python:
    def __init__(self,sub_duration):
        self.duration=sub_duration
    def Getter(self):
        return self.duration
    def Setter(self,sub_duration):
        self.duration=sub_duration
    def deleter(self):
        del self.duration
p=Python(3)
print(p.Getter())   # 3
p.Setter(6)
print(p.Getter())   # 6
p.deleter()
print(p.Getter())   # AttributeError: 'Python' object has no attribute 'duration'
"""

"""
#  property Decorator
class Python:
    def __init__(self,sub_duration):
         self.duration=sub_duration
    @property     # @property ---> Getter
    def data(self):
        return self.duration
    @data.setter     # --> setter() # @method_name.setter
    def data(self,sub_duration):
        self.duration=sub_duration
    @data.deleter     # @method_name.deleter
    def data(self):
        del self.duration
p=Python("3 Months")
print(p.data)     # 3 Months
p.data="5 Months"
print(p.data)     # 5 Months
del p.data
print(p.data)     # AttributeError: 'Python' object has no attribute 'duration'
"""



'''
class Mobile:
    def __init__(self,mob_name,price):
        self.mobile=mob_name
        self.price=price
    def Getter(self):
        return self.mobile, self.price
    def Setter(self,mob_name,price):
        self.mobile=mob_name
        self.price=price
    def Deleter(self):
        del self.mobile, self.price
m=Mobile("Iphone",15000000)
print(m.Getter())   # ('Iphone', 15000000)
m.Setter("Samsung",45000)
print(m.Getter())   # ('Samsung', 45000)
m.Deleter()
print(m.Getter())   # AttributeError: 'Mobile' object has no attribute 'mobile'
'''



"""
class Mobile:
    def __init__(self,mob_name,price):
        self.mobile=mob_name
        self.price=price
    @property
    def Mobile_Information(self):
        return self.mobile,self.price
    @Mobile_Information.setter
    def Mobile_Information(self,values):
        self.mobile, self.price=values
    @Mobile_Information.deleter
    def Mobile_Infornation(self):
        del self.mobile,self.price
m=Mobile("Samsung",56000)
print(m.Mobile_Information)   # ('Samsung', 56000)
m.Mobile_Information=("iphone",12500000)
print(m.Mobile_Information)   # ('iphone', 12500000)
del m.Mobile_Information
print(m.Mobile_Information)   # AttributeError: property 'Mobile_Information' of 'Mobile' object has no deleter
"""












# ************************************ MULTIPLE INHERITANCE  ***************************

# Step 1 :

# class Father:
#     def money(self):
#         print("Inherit Fathers Property")
# class























# **************************************   OPERATOR OVERLOADING  **************************************

"""
class Data:
    def __init__(self,a,b):  # d1=Data.__init__(self=d1,a=1,b=2) & d2=Data.__init__(self=d2,a=2,b=4)
        self.a=a
        self.b=b
    def __add__(self, other):
        return self.a+other.a, self.b+other.b    # d1 --> self.a=1 self.b=2

    def __sub__(self, other):
        return self.a-other.a, self.b-other.b

    def __mul__(self, other):
        return self.a*other.a, self.b*other.b

    def __truediv__(self, other):
        return self.a/other.a , self.b/other.b

d1=Data(1,2)           # d1 holds a=1 b=2
d2=Data(2,4)           # d2 holds a=2 b=4
print(d1+d2)   # (3, 6)      # (1+2, 2+4)
print(d1-d2)   # (-1, -2)    # (1-2, 2-4)
print(d1*d2)   # (2, 8)      # (1*2, 2*4)
print(d1/d2)   # (0.5, 0.5)  # (1/2, 2/4)

"""

# using string format
'''
class Data:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def __add__(self, other):
        return Data(self.a+other.a, self.b+other.b)

    def __sub__(self, other):
        return Data(self.a-other.a, self.b-other.b)

    def __str__(self):
        return f'{self.a} and {self.b}'

d1=Data(1,2)
d2=Data(2,4)
print(d1+d2)      # 3 and 6
print(d1-d2)      # -1 and -2

'''



# without return keyword
"""
class Data:
    def __init__(self,a,b):
        self.a=a
        self.b=b

    def __add__(self, other):
        print(self.a+other.a,self.b+other.b)

d=Data(1,2)
d1=Data(2,4)
d+d1    # 3 6
"""



'''
# Example 1 :
class Dog:
    def sound(self):
        print("BARK")

class Cat:
    def sound(self):
        print("MEOW")

class Duck:
    def sound(self):
        print("QUACK")

def Animal(x):
    x.sound()

I=[Dog(),Cat(),Duck()]     # I=Dog(), I=Cat(), I=Duck()
for i in (Dog(),Cat(),Duck()):
    Animal(i)

# BARK
# MEOW
# QUACK
'''





"""
# EXample 2 :
class Bird:
    def fly(self):
        print("Bird is Flying")

class Plane:
    def fly(self):
        print("Travelling through plane")
class Human:
    def fly(self):
        print("Playing on ground")
def check(q):
    q.fly()
for i in (Bird(),Plane(),Human()):
    check(i)
    print()
I=[Bird(),Plane(),Human()]
for k in I:
    check(k)
print()
x=Bird()
y=Plane()
z=Human()
check(x)
check(y)
check(z)
# Bird is Flying
# Travelling through plane
# Playing on ground
"""



'''
# Example 3 :

class Bird:
    def fly(self):
        print("Bird flying")
class Plane:
    def fly(self):
        print("Travelling through Plane")
class Human:
    def fly(self):
        print("Playing on ground")
# def Check(q):
    # q.fly()
for i in(Bird(),Plane(),Human()):
    i.fly()
# Bird flying
# Travelling through Plane
# Playing on ground
print()
i=Bird()   # new_var=ClassName()
i.fly()    #Bird flying
'''


"""
class Hii:
    name="Kiran"
    def display(self):
        print(f'My name is {self.name}')   
h=Hii()
print(h.name)   # Kiran
h.display()     # My name is Kiran
"""



'''
class Fun:
    def __init__(self,name,sal):
        self.name=name
        self.sal=sal
    def Data(self):
        print(f"My name is {self.name} and Total salary is {self.sal}")
f=Fun("Kiran",15000)
print(f.name)   # Kiran
print()
print(f.sal)    # 15000
f.Data()        # My name is Kiran and Total salary is 15000
print()
Fun.Data(f)     # My name is Kiran and Total salary is 15000
'''


"""
class Bank:
    _name="Ravi"
    _Acc_No=1234567890

    def Details(self):
        print(f"My name is {self._name} and min account number is {self._Acc_No}")
b=Bank()
b.Details()     # My name is Ravi and min account number is 1234567890
b._name="Ram"
b._Acc_No="656375724331"
print(b._name)    # Ram
print(b._Acc_No)  # 656375724331
"""



'''
class Bank:
    def __init__(self,pin):
        self._pin=pin
    def Getter(self):     # for getting the values
        return self._pin

    def Setter(self,pin): # For setting the vlaues
        self._pin=pin

    def deleter(self):    # For deleting the values
        del self._pin
b=Bank(1212)
print(b.Getter())   #1212
b.Setter(4356)
print(b.Getter())   # 4356
# b.deleter()
# print(b.Getter())   # AttributeError: 'Bank' object has no attribute '_pin'
'''



"""
class Student:
    def __init__(self,name,sub):
        self._name= name
        self._sub=sub

    def Getter(self):
        return self._name,self._sub
    def Setter(self,name,sub):
        self._name=name
        self._sub=sub
    def deleter(self):
        del self._name, self._sub
s=Student("Amit","Python")
print(s.Getter())                     # ('Amit', 'Python')
s.Setter("Raj","Java")
print(s.Getter())                     # ('Raj', 'Java')
s.deleter()
print(s.deleter())   # AttributeError: 'Student' object has no attribute '_name'
"""
























# ********************************** PRACTICE QUESTIONS *******************************************

'''
# Create a base class Person with name and a method display(). Inherit it in a class Student and add a new property roll_no.

class Person:
    def __init__(self,name):
        self.name=name
    def display(self):
        print(f"Person name is {self.name}")
class Student(Person):
    def __init__(self,name,roll_no):
        super().__init__(name)
        self.roll=roll_no
    def display(self):
        super().display()
        print(f"Roll number is {self.roll}")
s=Student("Amit",101)
s.display()
# output --> Person name is Amit
# Roll number is 101
'''

"""
#  Multiple inheritance
# Create two classes Artist and Engineer with their own methods. Inherit them into a Person class that can access both.

class Artist:
    def skills(self):
        print("Drawing and painting")
class Engineer:
    def skills(self):
        print("Solving technical problems")
class Person(Artist,Engineer):
    def show_skills(self):
        super().skills()
        Engineer.skills(self)
p=Person()
p.show_skills()
"""


'''
# Multilevel inheritance
# Create a class Animal, then inherit it into Mammal, and then into Dog. Show methods from all levels.

class Animal:
    def type(self):
        print("Its an Animal class")
class Mammal(Animal):
    def category(self):
        print("Its a mammal category of animals")
class Dog(Mammal):
    def breed(self):
        print("Its Labrador dog")
d=Dog()
d.type()
d.category()
d.breed()
# Output --> Its an Animal class
# Its a mammal category of animals
# Its Labrador dog

'''


'''
# Hierarchical inheritance
# Create a base class Vehicle with subclasses Car and Bike. Each subclass should have its own wheels() method.

class Vehicle:
    def category(self):
        print("Its a vehicle")
class Car(Vehicle):
    def wheels(self):
        print("Its 4 wheeler")
class bike(Vehicle):
    def wheels(self):
        print("Its a 2 wheeler")
c=Car()
b=bike()
c.category()
c.wheels()
b.category()
b.wheels()
# Output --> Its a vehicle
# Its 4 wheeler
# Its a vehicle
# Its a 2 wheeler
'''


"""
# Hybrid inheritance
# Use a combination of hierarchical and multiple inheritance. Create A as base, B and C inherit A, and D inherits both B and C.

class A:
    def feature_a(self):
        print("Feature A")
class B(A):
    def feature_b(self):
        print("Feature B")
class C(A):
    def feature_c(self):
        print("Feature C")
class D(B,C):
    def feature_d(self):
        print("Feature D")
o=D()
o.feature_a()
o.feature_b()
o.feature_c()
o.feature_d()
# Output --> Feature A
# Feature B
# Feature C
# Feature D
"""



"""
x=728
res=0
while x>0:
    n=x%10
    res=res*10+n
    x=x//10
print(res)3
"""





# ********************       14 august  25 ********************************

# constructor

# class Hii:
#     def __init__(self):
#         print("Consturctor 1")
#     def spam(self):
#         print("Spam method")
#     def __init__(self):
#         print("Constructor 2")
# h=Hii()
# h.spam()
# it will take updated one
# Constructor 2
# Spam method


# *************  Default Constructor / predefined constructor
'''
class Hii:
    def __init__(self):
        print("Consturctor 1")
    def spam(self):
        print("Spam method")
    def __init__(self):
        print("Constructor 2")
h=Hii()
Hii.__init__(h)
'''

# without parameterised constructor --> values will be fixed ---> how many time we create object we will get same output for every object
"""
class Bank:
    def __init__(self):
        acc_holder_name="Ram"
        acc_no=3214565643267
        balance=500000
        bname="SBI"
        IFSC_Code="SBINO6544"
        print(f"Account holder name is {acc_holder_name} "
              f"Account number is {acc_no} "
              f"Balance is {balance} "
              f"Bank name is {bname} and bank IFSC code is {IFSC_Code}")
b=Bank()
# Account holder name is Ram Account number is 3214565643267 Balance is 500000 Bank name is SBI and bank IFSC code is SBINO6544
Bank.__init__(b)

"""


# with parameterised constructor  -->
'''
class Bank:
    def __init__(self,acc_holder_name,acc_no,balance,bname,IFSC_Code):
        print(f"Account holder name is {acc_holder_name} "
              f"Account number is {acc_no} "
              f"Balance is {balance} "
              f"Bank name is {bname} and bank IFSC code is {IFSC_Code}")
b=Bank("Shyam",32452156,7689500,"ICICI","ICICI5432")
# Account holder name is Shyam Account number is 32452156 Balance is 7689500 Bank name is ICICI and bank IFSC code is ICICI5432
b1=Bank("syam",1234567789,900000,"HDFC","HDFC0086")
'''

# *********** instance variable   : syntax ---> self.var_name=value
# If we want to use local variable declare inside the constructor into the constructor itself then no need to use self but
# if we want same local variable in another method then we have to use self otherwise it will throw nameError
"""
class Bank:
    def __init__(self):
        self.acc_holder_name="Ram"
        self.acc_no=3214565643267
        self.balance=500000
        self.bname="SBI"
        self.IFSC_Code="SBINO6544"

    def Account_Details(self):
        print(f"Account holder name is {self.acc_holder_name} "
                  f"Account number is {self.acc_no} "
                  f"Balance is {self.balance} "
                  f"Bank name is {self.bname} and bank IFSC code is {self.IFSC_Code}")
b=Bank()
b.Account_Details()
# Account holder name is Ram Account number is 3214565643267 Balance is 500000 Bank name is SBI and bank IFSC code is SBINO6544

"""

'''
class ATM:
    def __init__(self,bal):
        self.bal=bal
    def deposit(self,amount):
        self.bal+=amount
        print(f'Total amount is {self.bal}')
z=ATM(1000)
z.deposit(2000)   # Total amount is 3000

ATM.bal=5000
print(z.bal)   # 3000
'''

"""
class Flipkart:
    def __init__(self,totalproduct, price, product_name):
        self.t=totalproduct
        self.p=price
        self.pn=product_name

    def order_details(self):
        print(f"Total products are {self.t} and its price is {self.p} "
              f" product name is {self.pn}")
f=Flipkart(10,50000,"Mobile")
f.order_details()   # Total products are 10 and its price is 50000  product name is Mobile
"""






















# To take private variable outside the class we call it as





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






#  *************************   Grooming for lenze **********************

# 1.
'''
d = {"A": [1, 2], "B": [2, 3], "C": [3, 4]}
inverse = {}

for key, values in d.items():
    for v in values:
        inverse.setdefault(v, []).append(key)

print(inverse)

# o/p-{1: ['A'], 2: ['A', 'B'], 3: ['B', 'C'], 4: ['C']}
'''


# 2.
'''
d1 = {"a": 1, "b": 2}
d2 = {"b": 3, "c": 4}
merged = {}

for k in set(d1) | set(d2):
    if k in d1 and k in d2:
        merged[k] = [d1[k], d2[k]]
    else:
        merged[k] = d1.get(k, d2.get(k))

print(merged)

#o/p-->{'b': [2, 3], 'a': 1, 'c': 4}
'''

# 3.Find Anagrams
"""
words = ["eat", "tea", "tan", "ate", "nat", "bat"]
anagrams = {}

for word in words:
    key = "".join(sorted(word))
    anagrams.setdefault(key, []).append(word)

print(anagrams)
# o/p--{'aet': ['eat', 'tea', 'ate'], 'ant': ['tan', 'nat'], 'abt': ['bat']}
"""


# Sep 09 - 3:31 pm
# 1.
"""
d = {"A": [1, 2], "B": [2, 3], "C": [3, 4]}

inverse = {}

for key, values in d.items():
    for v in values:
        inverse.setdefault(v, []).append(key)

print(inverse)

# o/p-{1: ['A'], 2: ['A', 'B'], 3: ['B', 'C'], 4: ['C']}
"""

# 2.
'''
d1 = {"a": 1, "b": 2}
d2 = {"b": 3, "c": 4}
merged = {}

for k in set(d1) | set(d2):
    if k in d1 and k in d2:
        merged[k] = [d1[k], d2[k]]
    else:
        merged[k] = d1.get(k, d2.get(k))

print(merged)
'''

#o/p-->{'b': [2, 3], 'a': 1, 'c': 4}


# 3.Find Anagrams
'''
words = ["eat", "tea", "tan", "ate", "nat", "bat"]
anagrams = {}

for word in words:
    key = "".join(sorted(word))
    anagrams.setdefault(key, []).append(word)

print(anagrams)
#o/p--{'aet': ['eat', 'tea', 'ate'], 'ant': ['tan', 'nat'], 'abt': ['bat']}
'''

# Sep 09 - 3:31 pm



# reverse a number
'''
def reversed(n):
    rev=0
    while n>0:
        digit=n%10
        if digit==0:
            digit=5
        rev=rev*10+digit
        n=n//10
    return rev
print(reversed(123))
'''

"""
words = ["eat", "tea", "tan", "ate", "nat", "bat"]
anagrams = {}

for word in words:
    key = "".join(sorted(word))
    anagrams.setdefault(key, []).append(word)

print(anagrams)
"""

'''
words = ["eat", "tea", "tan", "ate", "nat", "bat"]
anagram={}
for i in words:
    key="".join(sorted(i))
    anagram.setdefault(key,[]).append(i)
print(anagram)
'''


# ATM simulation
'''
class Account:
    def __init__(self,owner, balance=0):
        self.owner=owner
        self.__balance=balance

    def deposit(self,amount):
        self.__balance+=amount

    def withdraw(self,amount):
        if amount<self.__balance:
            self.__balance-=amount

    def get_balance(self):
        print(f"Available balance is {self.__balance}")

class SavingAccount(Account):
    def __init__(self,owner,balance=0,intrest_rate=0.05):
        super().__init__(owner,balance)
        self.intrest_rate=intrest_rate

    def add_intrest(self):
        intreset=self.get_balance() * self.intrest_rate
        self.deposit(intreset)
        print(f"adding intrest amount will be {intreset}")

acc=SavingAccount("Komal",23000)
acc.deposit(5000)
acc.withdraw(2500)
acc.get_balance()
acc.add_intrest()
acc.get_balance()
'''



# library
'''
class Library:
    def __init__(self):
        self.books={}

    def add_books(self,name,price):
        if name in self.books:
            print(f"Book ' {name} is already present")
        else:
            self.books[name]=price
            print(f"Book {name} added with price {price}")

    def update_price(self,name,price):
        if name in self.books:
            self.books[name]=price
            print(f"Price of {name} is updated to new price {price}")
        else:
            print(f"{name} is not available")
    def display_books(self):
        if not self.books:
            print("Books are not available")
        else:
            print("Books are available in library")
            for name,price in self.books.items():
                print(f"{name} : {price}")
l=Library()
l.add_books("Python",300)
l.add_books("Java",200)
l.update_price("Python",250)
l.display_books()
'''

"""
def reverse(n):
    rev=0
    while n>0:
        digit=n%10
        if digit==0:
            digit=5
        rev=rev*10+digit
        n//=10
    return rev
print(reverse(1060))
"""

"""
n=eval(input("Enter number : "))
res=0
product=1
while n!=0:
    rem=n%10
    if rem==0:
        rem=1
    res=res*product+res
    product=product*10
    n=n//10
print(res)
"""








# merging dictionary
"""
def merge_dict(dict1,dict2):
    result=dict1.copy()
    for key,values in dict2.items():
        if key in result:
            result[key]+=values
        else:
            result[key]=values
    return result
"""



# reverse a string

# def reverse