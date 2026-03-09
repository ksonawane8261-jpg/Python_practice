# Method without passing any object address argument
"""
class Sample:
    def demo(self):
        print("Good Morning")
        print(self)
s=Sample()
print(s)
s.demo()
Sample.demo(s)
"""


# Instance method without argument
"""
class Employee:
    def sal_cal(self):
        sal=8000
        print(f"Your total salary is {sal}")
e=Employee()
e.sal_cal()
Employee.sal_cal(e)
"""

# Instance method with argument
"""
class Employee:
    def sal_cal(self,sal):
        print(f"Monthly salary is Rs{sal} with 1000 OT total salary is Rs{sal+1000}")
e=Employee()
e.sal_cal(12000)
Employee.sal_cal(e,13000)
"""

# instance method with return type

"""
# WAP to check name is palindrome or not

class Palindrome:
    def Check(self):
        name=eval(input("Enter any string : "))
        if name==name[::-1]:
            return True,name
        else:
            return False,name
p=Palindrome()
print(p.Check())

"""


# Check whether data is individual or collection data type
"""
class Dtype:
    def check_dtype(self):
        data=eval(input("Enter any data : "))
        return data ,type(data)
d=Dtype()
print(d.check_dtype())

"""



##  Accessing class variable inside the instance method ---> using self object and classname

'''
# WAP to print ordered product and delivery product in amazon class
class Amazon:
    pname="watch"
    price=2500
    cname="Amith"
    cadd="#123 Banglore-427653"
    def order_product(self):
        print(f"Product name is {self.pname} and Its price is {self.price}")
    def delivery_product(self):
        print(f"Customer name is {Amazon.cname} and delivery address is {Amazon.cadd}")
a=Amazon()
a.order_product()
a.delivery_product()

'''

# Accessing class variable inside the method by class name and modifying by class name


class Qsp:
    rating="1"
    sub="SQL"

    def Display_rating(self):
        print(f"Your mock rating is {Qsp.rating}  for the subject {Qsp.sub}")
q=Qsp()
q.Display_rating()
q.rating="2"
q.Display_rating()
# Your mock rating is 1  for the subject SQL
# Your mock rating is 1  for the subject SQL
'''
Because inside the instance method , we are accessing by class name and modification done by object
any modification done by object will not affect on class level
'''