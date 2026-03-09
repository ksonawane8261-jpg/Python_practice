# OOPS : A language which is uses object for developing the software is called oops

# why oops :  - for storing data in organized way
#  - for accessing data in easy manner
#  - for reusability purpose
#  - for maintanibility

# CLASS  : class is a template or blueprint or design of an object
#            Class is a container which is a combination of attributes and property


# OBJECT : A physical existence of a class
#          object is a real world entity which has its own property and attributes which describes it
#          object will always pointing to class


# syntax : creating a class
"""
class Classname:
    variable
    method
    constructor
"""
from queue import PriorityQueue


# Any class which consist of 3 members

#  1 : class variable : a variable inside a class is called as class variable

# 2 : class method : a method inside a class is called as class method

# 3 : constructor : is a special member of the class

# If we want to access any member of the class from inside the class to outside the class then we can access in two ways :
#     1 : By using class name
#     2 : by creating an object


# SYNTAX TO CREATE AN OBJECT : new_var=ClassName()

# REFERENCE VARIABLE : A variable which is used to refer to an object is called as a reference variable

# EXAMPLE :


class Employee:
    eid=420
    ename="Kasab"
    gender="male"
# print(eid)       NameError: name 'eid' is not defined. Did you mean: 'id'?

# ACCESSING CLASS VARIABLE BY USING CLASS NAME

# print(Employee.eid)
# print(Employee.ename)
# print(Employee.gender)



# NOTE :

# if  we  mention (brackets) it will pointing to the main class only
# If we didnt mention (brackets) it will point to main class only
# e=Employee()           # Main class object address :  <__main__.Employee object at 0x000001FC1D477620>
# print(e)


# 2 : ACCESSING CLASS VARIABLE BY USING OBJECT

# e=Employee()
# print(e.ename)
# print(e.eid)
# print(e.gender)


"""
class Demo:
    a=10
    b=20
d=Demo()
print(d.a)
print(d.b)

print(Demo.a)
print(Demo.b)

"""

'''
class Demo:
    a=10
    b=20
d=Demo()    # object 1
d1=Demo()   # object 2

print(Demo.__dict__)

'''


# NOTE :
"""
- In RAM all the members of a class will be stored in dictionary format(key-value pair)
- Member name will be the key and its value will be the value
- Whenever we are creating an object for each object separate memory will be allocated and it will be poing to class
- Each object will have independent memory allocation 

"""

# CLASS MODIFICATION DONE BY CLASS WILL BE IMPACT ALL OTHER OBJECTS

# ANY MODIFICATION DONE BY CLASS WILL IMPACT ALL OTHER OBJECTS

# ANY MODIFICATION DONE BY OBJECT IT WILL NOT IMPACT TO CLASS AND OTHER OBJECT AND ALSO LOST THE CONNECTION BETWEEN CLASS AND OBJECT

# 1ST MODIFICATION IS DONE BY OBJECT AND THEN MODIFICATION DONE BY CLASS, THEN CHANGES DONE BY CLASS ARE NOT IMPACTING TO THE OBJECT

'''
class Demo():
    a=10
    b=20
d1=Demo()
d2=Demo()

'''
# WAY 1 : modification by class name
'''
# before modification
print(Demo.a)       # 10
print(d1.a)         # 10
print(d2.a)         # 10

# After modification in class
Demo.a=100
print(Demo.a)   # 100
print(d1.a)     # 100
print(d2.a)     # 100

# WAY 2 : modification done by object 1 : --> d1

d1.a=111
print(Demo.a)   # 100
print(d1.a)     # 111
print(d2.a)     # 100


# modification done by object 2 : -----> d2

d2.a=222
print(Demo.a)       # 100
print(d2.a)         # 222
print(d2.a)         # 222


# WAY 3 : modification done by object : d1

d1.a=1010
print(Demo.a)       # 100
print(d1.a)         # 1010
print(d2.a)         # 222

'''



























# SINGLE LEVEL INHERITANCE

"""
class Parent1 :
    bal="3lac"
    def house(self):
        print("Parent house")
class Child1(Parent1):
    def studying(self):
        print("Child is still studying")
c=Child1()
print(c.bal)
c.house()
c.studying()

"""




# MULTI LEVEL INHERITANCE

"""
class Grandpa:
    loc="pune"
    def villa(self):
        print("Grandpa villa")

class Father(Grandpa):           # Father ---> Grandpa
    loan="home"
    def House(self):
        print("House loan")

class Son(Father):               # Son----> Father class
    party_amount=10000
    def enjoy(self):
        print("")

s=Son()
print(s.party_amount)
s.enjoy()
print(s.loan)
s.House()
print(s.loc)
s.villa()

"""



'''
class Subject:
    def __init__(self,sub,mock):
        print(f"Mine subject is{sub} and mine rating is {mock}")

    def Grade(self):
        print("A grade student")

class Python(Subject):
    def __init__(self,total_mock_interview):
        super().__init__("python","*")
        print(f"Total mock interview : {total_mock_interview}")

class Inter()

'''


# METHOD RESOLUTION ORDER : MRO , WORKING --: LEFT TO WRITE

'''
class Dad:
    def demo(self):
        print("Its demo class")

    def x(self):
        print("X class :--> 100")
class Mom():

    def spam(self):
        print("Y class : 200")

class Son(Dad,Mom):
    def Happy(self):
        print("Happy Class")

x=Son()
# print(x.a)        # Attribute error

x.demo()
x.spam()
x.Happy()
x.x()

print(Son.__mro__)    # Its a property : (<class '__main__.Son'>, <class '__main__.Dad'>, <class '__main__.Mom'>, <class 'object'>)  Always working left to right

'''



# MULTIPLE INHERITANCE USING CONSTRUCTOR

"""
class Test:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def deatails(self):
        print(f'{self.name} and {self.age}')

class Test2:
    def __init__(self,loc,sub):
        self.loc=loc
        self.sub=sub

    def data(self):
        print(f'{self.loc} and {self.sub}')

class Test3(Test,Test2):
    def __init__(self,mock,timimg):
        Test.__init__(self,"abc",45)
        # super().__init__("xyz",45)
        Test2.__init__(self,"pune","sql")
        self.a=mock
        self.t=timimg

    def Data2(self):
        print(f'{self.a} and {self.t}')

t=Test3('*',"12:30AM")
t.Data2()
t.deatails()
t.data()

"""


""""
class Parent:

    def Gold(self):
        print("Gold class")

    def Money(self):
        print("Money loading")

class Child1(Parent):
    def Gold_gift(self):
        print("Gift class")

    def Money(self):
        super().Money()
        print("Money Loading :---> 2")

class Child2(Parent):

    def Silver(self):
        print("Silver class")

    # def Money(self):
    #     print("Money Loading")

# FIRST OBJECT FOR CHILD1 CLASS
# x=Child1()
# x.Gold()
# x.Gold_gift()
# x.Money()

# SECOND OBJECT FOR CHILD2 CLASS
y=Child2()
y.Gold()
y.Silver()
y.Money()

"""


"""
class Father:
    def P1(self):
        print("Parent property 1")

    def P2(self):
        print("Parent Properties 2")

class Mother:
    def M1(self):
        print("Mother properties 1")

    def M2(self):
        print("Mother properties 2")

class ch1(Father):
    def c1(self):
        print("Ch1 inherit properties of Father")

class ch2(Mother,Father):
    def c2(self):
        print("Ch2 inherit properties of Mother")

# x=ch1()
# x.P1()
# x.c1()
# x.P2()

y=ch2()
y.M1()
y.M2()
y.c2()
y.P1()
y.P2()

"""


# HAS RELATIONSHIP


class Book:
    def __init__(self):
        self.name="Book1"
        self.amount=999

    def Book_details(self):
        print(f'The book name is {self.name} and price is {self.amount}')

class Book2:
    def __init__(self):
        self.name2="Book2"
        self.amount2=876

    def Data(self):
        x=Book()
        print(x.amount)
        print(x.name)
        x.Book_details()    #call through object
        Book.Book_details(x) # call through the class name

        # OR

        self.new_vname=Book()
        self.new_vname.Book_details()
        print(self.new_vname.name)
        print(self.new_vname.amount)
        print(f'The second book name is {self.name2} and price is {self.amount2}')

b=Book2()
b.Data()