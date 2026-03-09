

# **********************  Exception Handling   *****************

"""
---> It is an event which triggers occurs suddenly while execution of the program is called exception
     Handling this kind of event during program execution is called exception handling
     or
---> expected or unexpected things happens suddenly is call exception handling

---> in any programming languages, there are 2 main types of errors

---> 1 : run time error --> we can handle run time errors

---> 2 : syntax error ---> we cant handle syntax errors because users did this mistakes so user will handle the mistakes itself

# In python there are 2 types of errors

---> 1 : pre-defined errors : errors which are internally present we cant modify or change the names of pre-defined errors

---> 2 : user defined errors : errors defined by the users

# HOW CAN WE HANDLE ERRORS ???

---> We can handle errors by using try block and except block

---> 1 : try block : While execution of the program in which line it is showing error that line we have to mentioned in try block
---> 2 : except block : To handle error in try block we go for except block

 # TYPES OF EXCEPT BLOCK : There are 4 types of except block

 1: Default except block
 2: Specific except block
 3: Multiple except block
 4: Generic except block

1 : Default except block : Whenever we dont know what kind of error occurs that time we go for default except block

 Syntax :
            try :
                statement (risk code / error line)
            except :
                statement


2 : Specific except block : Whenever we know what kind of error occurs that time we go for specific except block

syntax :
            try :
                statement(risk code/ error line)
            except exception name :
                statement


3 : Multiple except block : By using single try block we can handle multiple except block in multiple except block

syntax 1 :
            try:
                statement(error line)
            except exception_name:
                statement
            except exception_name:
                statement
            except exception_name:
                statement

syntax 2 :
            try:
                statement(error line)
            except (error1,error2,error3 , ...)
                statement



# 4 : Generic Except block : In generic ,we can use all kind of errors
If we want to know why the error is occurs that message we want to print that time we go for generic except block

Syntax :
        try :
            statement(error line)
        except Exception/BaseException as msg:
            print(msg)
            statement


"as" keyword : used to give an alias name for the exception name written in he except block



# ***************** Nested try and except block  *******************
--> If outer try block consist of error then out except block get executed
--> If in outer try block has no error then It will enter into inner try block
--> If there is no error It will execute try block else It will execute except block


syntax :
         try :
            statement(error line/ risk code)
            try :
                statement(error line/ risk code)
            except :
                statement
         except :
            statement


# ***************   User Defined Exception   **********************

--> Exceptions created by the users
--> When we want to create user defined exception we follow a syntax :
syntax :
            class user_defined_exception_name(Exception/BaseException):
                ...

            raise Exception_name("msg")


"""
from colorsys import ONE_SIXTH

# Example 1: of User defined exception
'''
class NegativeError(Exception):
    ...
raise NegativeError("Passing Negative Number")
'''

# Example 2 :
'''
class NagativeError(BaseException):
    ...
def check(n):
    if n<0:
        raise NagativeError
    else:
        print("Number is positive")
# check(-3)
check(7)
'''


# Example 3 :
'''
class PasswordLengthLessThan6(Exception):
    ...
class EnterValidPassword(Exception):
    ...
def password(pwd):
    if len(pwd)>6:
        if pwd.isalnum():
            print("Valid Password")
        else:
            raise EnterValidPassword
    else:
        raise PasswordLengthLessThan6
password("abc2456#@$")
'''


# Examples of Default except block

# Example 1:
"""
a=[1,2,3,4,5]
try:
    print(a[100])

except :
    print("Error handling")
"""

# Example 2 :
"""
d=[1,2,3,4,5]
try:
    print(d[6])
except:
    print("Error handled : 6th position is not present")
# Error handled : 6th position is not present
"""



# Examples on specific except block

#Example 1 :
'''
try:
   print(a[100])

except IndexError:
    print("IndexError solved")
'''

# Example 2 :
'''
a=10
b=0
try:
    print(a/b)
except ZeroDivisionError:
    print("Error handled : We cant divide by 0")
'''


# Example 3 :
'''
w="PYTHON"
try:
    print(w.append(111))
except AttributeError:
    print("Error handled : string datatype dont have append method")
'''

# Example 4 :
'''
d={34:56, 89:100}
try:
    print(d[24])
except KeyError:
    print("Error handled : Specified key is not present")
'''



# Examples on Multiple except block
# Example 1 :
"""
try:
    print(a[100])

except NameError:
    print("NameError is handled")
except ValueError:
    print("Value error handled")
except TypeError:
    print("TypeError is handled")
except IndexError:
    print("IndexError is handled")
except KeyError:
    print("KeyError is handled")
"""

# OR
'''
# example 2 :
a="hello hi"
try:
    print(a[100])
except(NameError,TypeError,KeyError,ValueError,NameError,AttributeError):
    print("Error handled")
'''



# Examples on Generic except block
"""
# Example 1 : 

x=[1,2,3,4,5]
try:
    print(x.upper())

except Exception as msg:
    print(msg)
"""

# Example 2 :
'''
y="Python"
try:
    print(y.append(21))
except Exception as msg:
    print(msg)
# 'str' object has no attribute 'append'
'''



# USERDEFINED ERRORS

"""
SYNTAX :
            class userdefined_errorname(Exception/BaseException):
                pass / ...
            def func_name():
                statement
                raise userdefined_errorname
            func_name()

"""

# EXAMPLE : 1

'''
class odderror(Exception):
    pass

def odd(x):
    if x%2==0:
        print("its even")
    else:
        raise odderror
odd(7)

'''

# EXAMPLE : 2

"""
class LeapError(Exception):
    pass

def leap(a):
    if a%4==0:
        return True
    else:
        raise LeapError
print(leap(2001))
print(leap(2024))

"""

# EXAMPLE : 3            error
'''
class AlphaError(Exception):
    pass
s=eval(input("Enter any character : "))
def alpha():
    if s.isalpha():
        print("Its a string")
    else:
        raise AlphaError
alpha()
'''



# EXAMPLE : 4

"""
class OperationError(Exception):
    pass
def op(a,b):
    if isinstance(a,int) and isinstance(b,int):
        return a+b
    else:
        raise OperationError
print(op(1,"s"))
# print(op(1,2))

"""

# EXAMPLE : 5

'''
class DatatypeError(Exception):
    pass

l=[1,2,3,4,"hi",[11,12,13],{45},True,False]
# l=["komal",[1,2,3],{5,6,7}]
def data(l):
    for i in l:
        if isinstance(i,(str,list,tuple,set,dict)):
            print(i,end=" ")
        else:
            raise DatatypeError
data([1,2,3,4,"hi",[11,12,13],{45},True,False])
# data(["komal",[1,2,3],{5,6,7}])
'''



#  ******************  try and except and else block finally block  ************************
"""
When Error is present in try block then except and finally block get execute
If in try block dont have error then try and else and finally block get executed
"""

'''
d=[1,2,3,4,5]
try:
    print(d[11])
except IndexError:
    print("IndexError Handled")
else:
    print("No Error")
finally:
    print("Execution Completed")
    
# IndexError Handled
# Execution Completed
'''

# Example nested try and except block
'''
a=10
b=5
try:
    print(a/b)
    try :
        print(a/3)
    except NameError:
        print("Name Error Handled")
    else:
        print("No Error")
    finally:
        print("Inner block execution completed")
except:
    print("No Error")
else:
    print("Check the code")
finally:
    print("complete execution done")
# 2.0
# 3.3333333333333335
# No Error
# Inner block execution completed
# Check the code
# complete execution done
'''

# Example 2 :
'''
class MetroError(Exception):
    pass
def demo(x):
    if x>0:
        print("Its +ve number")
    else:
        raise MetroError
demo(-10)
demo(10)
'''



# Example :
'''
class InValidePasswordError(BaseException):
    ...
def length(x):
    if x==10:
        print("Valid Password")
    else:
        raise InValidePasswordError
length(9)
'''


"""
def Division(a,b):
    try:
        res=(a/b)
        print(res)
    except ZeroDivisionError:
        print("ZeroDivisionError Handled")
    else:
        print("No Error")
    finally:
        print("Code execution completed")
# Division(10,5)
Division(10,0)

# 2.0
# No Error
# Code execution completed
# ZeroDivisionError Handled
# Code execution completed
"""

'''
try :
    file=open("Python.txt","r")
    print(file.read())
except FileNotFoundError :
    print("FileNotFoundError Handled") 
'''


"""
try :
    age=int(input("Enter the number : "))
    print(age)
except ValueError:
    print("ValueError Handled")

"""














# Lambda function example

#lambda examples// Anonymous function

#1.wap to find square and cube of given number

'''
x=lambda a:(a**2,a**3)
print(x(7))
'''


#2.wap to check the given number is palindrome or not

'''
y=lambda p:f"{p} its a palindrome" if p==p[::-1] else f"{p} Its not a palindrome"
print(y("level"))
print(y("sql"))

'''



# 3.wap to convert negative number to positive number

'''
z=lambda a:abs(a)
print(z(-6))
'''



# 4.wap to return the key of a dictionary

"""
a={"hello":"Sony","How":"are","you":"bye"}

t=lambda k:k.keys()
print(t(a))
"""

# 5.wap to check if the number is even or odd

"""
x1=lambda s:f"{s} its a even number" if s%2==0 else f"Its odd number"
print(x1(7))
print(x1(8))
"""

# 6.wap which returns first element of a sequence
"""
a=[1,2,3,4,5]
y1=lambda s:s[0]
print(y1(a))

t=(11,22,33)
y2=lambda d:d[0]
print(y2(t))

s="prohramming"
y3=lambda k:k[0]
print(y3(s))
"""



# 7.wap which returns length of any iterable

"""
s="programming language"

z1=lambda l:(l,len(l))
print(z1(s))

"""


# 8.wap which returns the list of squares of numbers in a list

"""
l=[2,3,4,5,6]
z2=lambda d:[d**2 for d in l]
print(z2([2,3,4,5,6]))
"""



# 9.wap to check list elements are palindrome or not

"""
l=["nayana","kayak","mom","school","bag","dad"]

z3=lambda p:[p==p[::-1] for p in l]
print(z3(l))

"""

# 10.wap to print the numbers present in a list with their corresponding indices pair

"""
l=[100,200,300,400,500]

a1=lambda i:enumerate(i)
print(list(a1(l)))

"""

# 11.wap to check a data is sequence if it is sequence then return length pair else type pair

"""
# s="programming python"
s={1,2,3,4,5}
a2=lambda d:(d,len(d)) if isinstance(d,(str,list,tuple)) else (d,type(d))
print(a2(s))
"""



# 12.wap to check given number is divisible by 5 and 3

"""
d1=lambda n:f"{n} is divisible by 5 and 3" if (n%5==0 and n%3==0) else f"its not divisible by 5 and 3"
print(d1(10))
print(d1(15))

"""

# 13.wap to check even or odd,if it is even return square of that value else square root of that
# value

"""
s1=lambda f:(f**2) if f%2==0 else (f**0.5)
print(s1(49))
print(s1(24))

"""


# 14.wap to check len of given string ,if length is even return as it is else return reverse
# of that string

"""
# s="programming language"
s="pythonk"
a=lambda r:r if len(r)%2==0 else r[::-1]
print(a(s))
"""

# 15.wap to check length of given string and return value and length in tuple and dictionary

"""
s="programming knowledge"

q=lambda c:((c,len(c)),{c:len(c)})
print(q(s))
"""

































