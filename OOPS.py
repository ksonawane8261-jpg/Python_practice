# OBJECT ORIENTED PROGRAMMING

# (CLASS AND OBJECT)


#
# class Employee:
#     eid=420
#     ename="Kasab"
#     gender="Male"
# # print(eid)
#
# #  ACCESSING VARIABLES USING CLASSNAME
#
#
# print(Employee.eid)
# print(Employee.ename)
# print(Employee.gender)
#
# e=Employee    # without () --> main class only
# print(e)

# e1=Employee()
# print(e1)      # with () --> main class object address


# ACCESSING CLASS VARIABLE BY USING OBJECT

# e=Employee()
# print(e.ename)
# print(e.eid)
# print(e.gender)


# class Demo:
#     a=10
#     b=20
# d=Demo()
# d1=Demo()













#
# print(Demo.__dict__)

'''
class Demo:
    a=10
    b=20
d1=Demo()
d2=Demo()
'''

# WAY 1 ---> MODIFICATION BY CLASS NAME

# BEFORE MODIFICATION

# print(Demo.a)
# print(d1.a)
# print(d2.a)

# AFTER MODIFICATION

# Demo.a=100
# print(Demo.a)
# print(d1.a)
# print(d2.a)

# WAY 2 ---> MODIFICATION DONE BY OBJECT1 ---> d1

# d1.a=111
# print(Demo.a)
# print(d1.a)
# print(d2.a)

# MODIFICATION DONE BY  OBJECT1 --> d2

# d2.b=222
# print(Demo.b)
# print(d1.b)
# print(d2.b)


# WAY 3 : MODIFICATION DONE BY OBJECT THEN AGAIN MODIFICATION DONE BY CLASS

"""


"""

'''
class Test:
    def spam(self):
        print(self)
        print("good afternoon")
t=Test()
print(t)
t.spam()
t.spam()
# t.spam(t)   # TypeError: Test.spam() takes 1 positional argument but 2 were given

Test.spam(t)

'''

'''
class Flipkart:
    def Product(self,name):
        print(f'My product name is {name}')

x=Flipkart()                      # by using object
x.Product("watch")

Flipkart.Product(x,"pen")   # by using class name

'''

'''
class Employee:
    def Worker(self):
        sal=800           # local variable
        print(f'Total salary is {sal}')
e=Employee()         # new_var=classname
e.Worker()          

Employee.Worker(e)

'''


'''
class Flipkart:
    P_name="watch"
    P_amount=5000
    P_add="Pune"

    def delivery(self):
        print(f"My product name is {Flipkart.P_name} and total amount is {Flipkart.P_amount} and address is {Flipkart.P_add}")
        print(f"My Product name is {self.P_name} and total amount is {self.P_amount},and address is {self.P_add}")
k=Flipkart()
k.delivery()

Flipkart.delivery(k)

'''

"""
class Amazon:
    P1_name="Watch"
    P2_name="Chain"
    P3_name="Ring"
    P1_amt=5000
    P2_amt=3000
    P3_amt=7000
    P_add="Pune"

    def delivery1(self):
        print(f"My product name is {Amazon.P1_name} and product amount is {Amazon.P1_amt} and address is {Amazon.P_add}")

    def delivery2(self):
        print(f"My product name is {Amazon.P2_name} and product amount is {Amazon.P2_amt} and address is {Amazon.P_add}")

    def delivery3(self):
        print(f"My product name is {Amazon.P3_name} and product amount is {Amazon.P3_amt} and address is {Amazon.P_add}")

    def delivery4(self):
        print(f'{self.delivery1()} and {self.delivery2()} and {self.delivery3()}')



k=Amazon()
# k.delivery1()
# k.delivery2()
# k.delivery3()
# k.delivery4()
k.delivery4()
"""


'''
class Demo:
    @classmethod
    def spam(cls):
        print(cls)
        print("Class method")
d=Demo()
print(d)         # <__main__.Demo object at 0x0000021EEFC5DD60>
# calling through the object
d.spam()        # d.spam(d)
# calling through the classname
Demo.spam()   # Demo.spam(d)

'''





'''
class Funny:
    @classmethod
    def demo(cls,name):
        print(f'{name}')

    @classmethod
    def spam(cls,age):
        print(f'{age}')

    def spam2(self,loc):
        print(f'{loc}')

f=Funny()
f.demo("xyz")
f.spam(45)

Funny.demo("abc")
Funny.spam(77)


f.spam2("Pune")
Funny.spam2(f,"Pune2")

'''


'''
class Pyspider:
    batch="PowerBI"
    batch2="selenium"

    @classmethod
    def A1Batch(cls):
        print(f'{cls.batch}')

    @ classmethod
    def A2Batch(cls):
        print(f'{cls.batch2}')

    @classmethod
    def E1Batch(cls):
        print(f'{cls.batch2}')

x=Pyspider()
# print(x.batch)

x.A1Batch()
x.A2Batch()
x.E1Batch()

'''





# CONSTRUCTOR

'''
class Hi:

    def __init__(self):
        print("its a constructor class")
    def spam(self):
        print("spam")

x=Hi()
x.spam()

Hi.__init__(x)
Hi.spam(x)

'''

"""

class Checking:
    def __init__(self):
        print("First method")

    def __init__(self):
        print("second method")
x=Checking()


"""

"""
class Bank:
    def __init__(self):
        #local variable
        C_name="sonu"
        bank_name="SBI"
        acc_number=446548753
        bal=557653
        ifsc_code="SBI00007543"
        print(f'My name is {C_name} and banck name is {bank_name} and account number is {acc_number} and ifse code is {ifsc_code}')
b=Bank()
b1=Bank()
b2=Bank()

"""




# class Bank:
#     def __init__(self,C_name,bank_name,acc_number,bal,ifsc_code):
#         print(f'My name is {C_name} and banck name is {bank_name} and account number is {acc_number} and ifse code is {ifsc_code}')




"""
class Bank:
    def __init__(self):
        self.bal=0.0

    def Amount(self,amt):
        self.bal+=amt
        print(f'Total balance is {self.bal}')
x=Bank()
Bank.bal=2000
x.Amount(1000)

# modification through object
x.bal=5000
x.Amount(5000)
"""








"""
 # self.var_name=value
class Car:
    def __init__(self):
        self.name="BMW"      # self.var_name=value --> instance variable --> restricted for constructor only
        self.color="Black"
        self.amount="2CR"
        self.model=2024
    def Car_details(self):
        print(f'my car name is {self.name} and car color is {self.color} and total amount is {self.amount} and car model is {self.model}')

x=Car()
x.Car_details()

"""

'''
# WITH PARAMETERIZED CONSTRUCTOR

class Car:
    def __init__(self,name,color,amount,model):
        self.name=name
        self.color=color
        self.amount=amount
        self.model=model

    def Car_details(self):
        print(f'My car name is {self.name} and car color is {self.color} and total price is {self.amount} and model is {self.model}')
x=Car("BMW","Black",75734,2024)
x.Car_details()

'''




# default constructor

# class Details:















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




























