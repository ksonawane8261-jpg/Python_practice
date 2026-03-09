# HOW TO CREATE A CLASS

'''
class ClassName:
    variable
    method
    constructor
object=ClassName()
object.methodname()
classname.methodname()
'''
from fontTools.cffLib import privateDictOperators, PrivateDict

# ACCESSSING CLAS VARIABLES OUTSIDE THE CLASS
"""
class Student:
    name="Abhi"
    rno=121
    sub="Python"
s=Student()
# print(name)  # NameError: name 'name' is not defined
# Accessing class variables by using object
print(s.name)  # Abhi
print(s.rno)   # 121
print(s.sub)   # Python
# Accessing class variables by using Class name
print(Student.name)
print(Student.rno)
print(Student.sub)

# Inside the class all the data present in key value pair
print(Student.__dict__)
# {'__module__': '__main__', 'name': 'Abhi', 'rno': 121, 'sub': 'Python', '__dict__': <attribute '__dict__' of 'Student' objects>, '__weakref__': <attribute '__weakref__' of 'Student' objects>, '__doc__': None}

"""



# MODIFICATION
'''
class Fun:
    x=10
    y=20
a=Fun()
b=Fun()

# Before modification
print(Fun.x)   # 10
print(Fun.y)   # 20
# After modification through Class Name
print("MODIFICATION")
Fun.x=100
print(Fun.x)  # 100
print(a.x)    # 100
print(b.x)    # 100
# Before modification in object
print("BEFORE MODIFICATION IN OBJECT")
print(Fun.y)  # 20
print(a.y)    # 20
print(a.y)    # 20
# After modification in object
print("AFTER MODIFICATION IN OBJECT")
b.y="Python"
print(Fun.y)  # 20
print(b.y)    # Python
print(a.y)    # 20
# Again modification in class
print("AGAIN MODIFICATION IN CLASS NAME")
Fun.y="AI"
print(Fun.y)   # AI
print(a.y)     # AI
print(b.y)     # Python
'''






# *********************  ABSTRACTION ******************************

from abc import ABC, abstractmethod

"""
class Test(ABC):
    @abstractmethod
    def subject(self):
        pass
    @abstractmethod
    def location(self):
        pass
    @abstractmethod
    def name(self):
        pass
class Student(Test):
    def subject(self):
        print("I am studying Python subject")
    def location(self):
        print("I am living in pune")
    def name(self):
        print("My name is john")
s=Student()
s.subject()
s.location()
s.name()
# I am studying Python subject
# I am living in pune
# My name is john

"""




'''
class Bank(ABC):
    @abstractmethod
    def balance(self):
        ...
    @abstractmethod
    def deposit(self,amt):
        ...
    @abstractmethod
    def withdrawal(self,amt):
        ...
class ATM(Bank):
    def __init__(self,acc_holder_name,bal):
        self.name=acc_holder_name
        self.bal=bal
    def balance(self):
        print(f"My name is {self.name} and current balance is {self.bal}")
    def deposit(self,amt):
        self.bal+=amt
        print(f"total depositing amount is {amt}")
        print(f"After depositing amt Total amount will be {self.bal}")
    def withdrawal(self,amt):
        self.bal-=amt
        print(f"Total deposing amount is {amt}")
        print(f"After withdraw amt Remaining balance will be {self.bal}")
a=ATM("Abhi",20500)
a.balance()
a.deposit(30000)
a.withdrawal(5000)
# My name is Abhi and current balance is 20500
# After depositing amt Total amount will be 50500
# After withdraw amt Remaining balance will be 45500
'''


class Theater(ABC):
    @abstractmethod
    def Movie_1(self,name,budget):
        pass
    @abstractmethod
    def Movie_2(self,name,collection):
        pass
    @abstractmethod
    def Movie_3(self,name,rating):
        pass
class Movie(Theater):
    def __init__(self,name):
        self.name=name

    def Movie_1(self,name,budget):
        print(f"The Movi name is {self.name} and its budget is {budget}")
    def Movie_2(self,name,collection):
        print(f"Movie name is {name} ant It collecting {collection}")
    def Movie_3(self,name,rating):
        print(f"Movie name is {name} and rating of this movie will be {rating}")
m=Movie("Raid")
m.Movie_1("Saiyara","5 core")
m.Movie_2("Golmal","15 core")
m.Movie_3("Chava","5 Star")
