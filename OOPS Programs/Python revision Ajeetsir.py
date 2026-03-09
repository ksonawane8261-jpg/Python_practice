# method overloading
'''
class sample:
    def add(self,a):
        print("Addition 1")
        print(a)
    def add(self,a,b):
        print("Addition 2")
        print(a+b)
    def add(self,a,b,c):
        print("Addition 3")
        print(a+b+c)
s=sample()
# s.add()  # TypeError: sample.add() missing 3 required positional arguments: 'a', 'b', and 'c'
# s.add(1)   # TypeError: sample.add() missing 2 required positional arguments: 'a', 'b', and 'c'
# s.add(1,2) # TypeError: sample.add() missing 1 required positional arguments: 'a', 'b', and 'c'
s.add(1,2,3) # Addition 3   6
'''



"""
#   Method Overloading : by default parameters
class over:
    def method(self,a):
        print(a)
    def method(self,a,b):
        print(a+b)
    def method(self,a=0,b=0,c=0):
        print(a+b+c)
o=over()
o.method(1)
o.method(1,2)
o.method(1,2,3)
"""



# Constructor overloading :
'''
class Sample:
    def __init__(self,a):
        print(a)
    def __init__(self,a,b):
        print(a+b)
    def __init__(self,a,b,c):
        print(a+b+c)
# s=Sample(1)  # TypeError: Sample.__init__() missing 2 required positional arguments: 'b' and 'c'
# s=Sample(1,2)  # TypeError: Sample.__init__() missing 1 required positional arguments: 'b' and 'c'
# s=Sample(1,2,3)   # 6
'''


"""
class Sample:
    def __init__(self,a):
        print(a)
    def __init__(self,a,b):
        print(a+b)
    def __init__(self,a=0,b=0,c=0):
        print(a+b+c)
s=Sample(4)  # 4
s1=Sample(3,5)  # 8
s2=Sample(2,3,4)  # 9
"""


# ******************   Single level inheritance    ******************

'''
# step 1 : Without arguments

class Parent1:
    bal="3Lac"
    def house(self):
        print("Parent property")

class Child(Parent1):
    def study(self):
        print("Child is studying")
c=Child()
print(c.bal)   # 3Lac
c.house()      # Parent property
c.study()      # Child is studying

print(Parent1.__dict__)
# {'__module__': '__main__', 'bal': '3Lac', 'house': <function Parent1.house at 0x00000126AB359C60>, '__dict__': <attribute '__dict__' of 'Parent1' objects>, '__weakref__': <attribute '__weakref__' of 'Parent1' objects>, '__doc__': None}
'''

# step 2 : Multiple methods within single class
"""
class Dad:
    def demo(self):
        print("Demo method")
    def villa(self):
        print("Dad gift")
class Child(Dad):
    def spam(self):
        print("Spam method")
    def bike(self):
        print("Royal Enfield")
c=Child()
print(dir(c))
# ['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__',
# '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__',
# '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__',
# 'bike', 'demo', 'spam', 'villa']

c.demo()
c.villa()
c.spam()
c.bike()
# Demo method
# Dad gift
# Spam method
# Royal Enfield
"""


# step 3 : Method overriding using super() function
'''
class Dad:
    def demo(self):
        print("Parent class demo method")
class Child(Dad):
    def demo(self):
        super().demo()
        print("Child class Demo method")
c=Child()
c.demo()
# Parent class demo method
# Child class Demo method
'''

# step 4 : with parameters
'''
class Dad:
    def demo(self,name,sal):
        print(f"My name is {name} and Total salary is {sal}")
class Child(Dad):
    def demo(self,EmpId,loc):
        super().demo("Abhi",35000)
        print(f"Employee Id is {EmpId} and his location is {loc}")
c=Child()
c.demo(101,"Pune")
# My name is Abhi and Total salary is 35000
# Employee Id is 101 and his location is Pune
'''

"""
class Dad:
    def demo(self,name,sal):
        print(f"My name is {name} and salary is {sal}")
class Child(Dad):
    def demo(self,name,sal,EmpId,loc):
        super().demo(name,sal)
        print(f"Employee ID is {EmpId} and location is {loc}")
c=Child()
c.demo("Amit",25000,111,"Deccan")
# My name is Amit and salary is 25000
# Employee ID is 111 and location is Deccan
c1=Child()
c1.demo("Niya",45000,222,"wakad")
# My name is Niya and salary is 45000
# Employee ID is 222 and location is wakad
"""




# *************** Multilevel inheritance   *************************
"""
class Grandpa:
    def land(self):
        print("Grandpa land property")
class Father(Grandpa):
    def car(self):
        print("Father car")
class Child(Father):
    def study(self):
        print("Child study")
c=Child()
c.land()
c.car()
c.study()
# Grandpa land property
# Father car
# Child study
"""



# ************* Multiple Inheritance  **********************
"""
class Restaurant:
    def food(self):
        print("Order a Food")
class Delivery(Restaurant):
    def deliver(self):
        print("Delivering a food")
class receive(Delivery):
    def revieved(self):
        print("Received a food")
r=receive()
r.food()
r.deliver()
r.revieved()
# Order a Food
# Delivering a food
# Received a food
"""


# *******************  Hierarchical inheritance  ***********************
'''
class Qspider:
    def course(self):
        print("Multiple Courses")
class Python(Qspider):
    def select1(self):
        print("Python Full Stack")

p=Python()
p.course()
p.select1()
# Multiple Courses
# Python Full Stack

class Java(Qspider):
    def select2(self):
        print("Java Full Stack")
j=Java()
j.course()
j.select2()
# Multiple Courses
# Java Full Stack

class Webtech(Qspider):
    def select3(self):
        print("Frontend Development")
w=Webtech()
w.course()
w.select3()
# Multiple Courses
# Frontend Development
'''


# Constructor overloading with parameters  : Single inheritance
'''
class Flipkart:
    def __init__(self,Pname,Price):
        print(f"Product name is {Pname} and its price is {Price}")
class Order(Flipkart):
    def __init__(self,Pname,Price,Ttl_product):
        # super().__init__("Mobile",50000)
        #or
        # super().__init__(Pname="Mobile",Price=65000)
        #or
        super().__init__(Pname,Price)
        print(f"Total number of products are {Ttl_product}")
o=Order("Laptop",70000,23)
'''



# Method overriding












"""
# program to find hcf
n1=eval(input("Enter first number : "))
n2=eval(input("Enter second number : "))
hcf=0
i=1
while i<=n1 and i<=n2:
    if n1%i==0 and n2%i==0:
        hcf=i
    i=i+1
print(f"HCF of both numbers {n1} and {n2} is {hcf}")
"""

# without using count function  count of each occurance of character
'''
st="Hello"
d={}
for i in st:
    if i not in d:
        d[i]=1
    else:
        # d[i]=d.get(i)+1
        d[i]+=1
print(d)
'''
#   OR

'''
st="Hello how are you"
d={}
for i in st:
    d[i]=d.get(i,0)+1
print(d)
'''


# 3 reverse of number


# armstrong number --> length would be the summation of cubes of number   -->
# 153 --> 1cube+5cub+3+cub=153
# log(n)10(base 10)+1
"""
n=123
cnt=0
res=n
while n>0:
    cnt+=1
    n//=10  # n=n//10
print(f"Number of digit is {cnt}")
"""

'''
# n=eval(input("Enter any number : "))
n=1634
arm=0
cnt=0
res=n
while n>0:
    rem=n%10
    arm+=rem**cnt
    n=n//10
if res==arm:
    print(arm)
'''




# convert decimal to binary number without bin() function
"""
n=eval(input("Enter any decimal number : "))
st=""
while n>0:
    if n%2==0:
        st='0'+st
    else:
        st='1'+st
    n//=2
print(st)
"""

'''
n=eval(input("Enter any binary number : "))
product=1
binary=0
while n>0:
    rem=n%2
    bin=rem*product+binary
    product=product*10
    n//=2
print(product)
'''



# binary to decimal

"""
n=eval(input("Enter any binary number : "))
decimal=0
i=0
while i<len(n):
    if n[i]==1:
        decimal=decimal*2
        i+=1
    else:
        pass
print(decimal)
"""


'''
n=eval(input("Enter binary number : "))
i=0
decimal=0
while n>0:
    rem=n%10
    if rem==1:
        decimal+=2**i
    i+=1
    n//=10
print(decimal)
'''







