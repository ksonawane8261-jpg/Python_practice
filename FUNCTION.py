"""
 *******************************************   FUNCTION  ***************************************

--> function is a set of statements or block of statements it will get executed whenever it is called the function
--> function will never get executed  without calling, we should call explicitly
--> How many times we call the function,those many time it will get executed and give output

functions are classified into 2 types

1 : pre-defined / built-in function :


--> The functions which are already defined or present in software
    and we will utilize them as a predefined functions
--> We cant modify pre-defined functions
--> Examples : print(), len(), input(), type(), isinstance(), int(), list()

2 : user defined function :
--> There are functions which are defined by the user based on customer requirement specification
    is called user defined functions
--> we can modify use defined functions
--> syntax :
            def function_name(parameters):   # function declaration
                statement 1
                statement 2
                statement 3
                statement 4
                return data
            function_name(arguments)         # function calling


--> If we write function name without (parenthesis) then it is just a function name
    It will print memory address of the function

"""


# 1 : wap to perform addition of 2 number

'''
def addition():
    a=10
    b=20
    print(f"addition :{a+b}")
addition()
'''


# 2: wap to check string is palindrome or not
'''
def palindrome():
    name="mom"
    if name==name[::-1]:
        print("Its a palindrome")
    else:
        print("Its not a palindrome")
palindrome()
print(name)
'''
'''
def palindrome():


    name="mom"
    if name==name[::-1]:   # mom == mom
        return  True , name
    else:
        return False, name
print(palindrome())
'''




'''
# by taking user input

def check_palindrome():
    name=eval(input("Enter any string : "))
    if name==name[::-1]:
        print("its a palindrome")
    else:
        print("Its not a palindrome")
check_palindrome()

'''



# FUNCTION PROGRAMS

'''
# 1. wap to add two numbers

# with parameters

def funny(a,b):
    print(a+b)
funny(20,40)

'''

"""
# without passing parameters and arguments

def greet():
    print("good evening")
greet()

"""

"""
def fun():
    print("fun method")
print(fun)
fun()

"""

'''
# 4 : wap to check given character is palindrome or not

a="mom"
def palindrome():
    if a==a[::-1]:
        print("Its a palindrome")
    else:
        print("Its not a palindrome")
palindrome()


def palindrome(a):
    if a==a[::-1]:
        print("Its a palindrome")
    else:
        print("Its not a palindrome")
palindrome("level")
palindrome("sql")

'''

'''
# taking user input

def palindrome():
    name=eval(input("Enter any string : "))
    if name==name[::-1]:
        print("Its a palindrome")
    else:
        print("Its not a palindrome")
palindrome()

'''


"""
# 5 : wap to print all collection data type elements

l=[1,2,3,4,"hi",[11,12,13],{45},True,False]
for i in l:
    if isinstance(i,(str,list,set)):
        print(i)

def check(l):
    for i in l:
        if isinstance(i,(str,list,set)):
            print(i)
check(l)
check([1,2,3,4,"hi",[11,12,13],{45},True,False])

"""



# return keywords uses
'''
def funday1():
    name="Rohit"
    print(name)
funday1()
# print(name) # we cant access local variable outside the function ,
# if we want to access outside  we have to use return keywaor
'''
"""
def funday1():
    name="Rohit"
    return name
x=funday1()
print(x)
    # Or
print(funday1())

# without print statement

funday1()        # output ----------> blabk space

"""

"""
# wap to add three numbers and do sub/mul/div

def operation(a,b,c):
    x=a+b+c
    y=a-b-c
    z=a*b*c
    z1=a/b/c
    return x,y,z,z1
print(operation(4,6,8))

# we cant use multiple return keywords in function

# syntax of return : return data1,data2,data3,....

# the out of return always in tuple formate () whenever we are using multiple operations

"""

"""
# POSITIONAL ARGUMENTS : ----> used for limited arguments

def student_details(name,id,class_number,clg_name,loc):
    print(name,id,class_number,clg_name,loc)
student_details("vikas",123,12,"PDEA","pune")
# student_details("vikas",123,12)  # missing 1 argument
student_details()                  # error

"""


"""
# VARIABLE POSITIONAL ARGUMENT     --------->  *args --> used when wants to pass multiple arguments

def check(*args):
    print(args)            # output in tuple form (1, 2, 3, 4)
check(1,2,3,4, "a","b","c","d")
check()               # output : --> () ---> empty tuple

"""

"""
# unpacked output

def check(*args):
    # print(args)      # output : (1, 2, 3, 4, 5, 6, 'a', 'b', 'c', 'd', 'e')
    print(*args)       # output : 1 2 3 4 5 6 a b c d e
check(1,2,3,4,5,6,"a","b","c","d","e")

"""

"""
# KEYWORD ARGUMENTS   (= : EQUAL TO SIGN IS MANDATORY)  (PARAMETER = ARGUMENT)

def operation(a,b,c):
    print(a,b,c)
operation(a=1,b=2,c=3)           # output : 1 2 3
# operation(a=1,b=2)               # output : TypeError: operation() missing 1 required positional argument: 'c'
operation()                         # output : TypeError: operation() missing 3 required positional arguments: 'a', 'b', and 'c'

"""

# VARIABLE KEYWORD ARGUMENTS (**kwargs : ** is mandatory)
'''
def check(**kwargs):
    # print(kwargs)
    return  kwargs

# check()               # output : {}  : empty dictionary
print(check(a=1,b=2,c=3,d="hii",e="hello",f="kickstart",g="ball"))
'''

# unpacked keywords             # Error

"""
def check(**kwargs):      
    print(*kwargs)           # output : only keys will be unpacked
check()                      # output : {} : empty dictionary              # output : TypeError: check() missing 1 required positional argument:
check(a=1,b=2,c=3,d="hii",e="hello",f="kickstart",g="ball")   # output : a b c d e f g : -> unpacked formate
"""
# combination of both variable positional and variable keyword arguments(*args and **kwargs)

"""
def funny(*args,**kwargs):        
    print(args,kwargs)
funny()                    # () {}
funny(1,2,3,4,a="A",b="B",c="C")   # (1, 2, 3, 4) {'a': 'A', 'b': 'B', 'c': 'C'}

"""

'''
def Check1(*args,**kwargs):
    # print(*kwargs)
    print(args,kwargs)
Check1()                   # output : () {}
Check1(1,2,3,4,a="A",b="B",c="C")    # output : (1, 2, 3, 4) {'a': 'A', 'b': 'B', 'c': 'C'}

'''


"""
# ONLY POSITION ARGUMENTS : ----> here we use forward slash(/)
# in only positional argument before forward slash we have to pass only positional parameters/ arguments
# and after forward slash we can pass either positional or keyword argument

def operation(a,b,/,c):
    print(a,b,c)
operation(1,2,3)      # 1 2 3
operation(1,2,c="c")     # 1 2 c
operation(1,b="B",3)        # SyntaxError: positional argument follows keyword argument

"""

'''
# ONLY KEYWORD ARGUMENT : (* : we have to *)
# in only keyword argument , before * we can pass positional or keyword arguments
# but after * we have to pass only keyword argument

def fun(a,*,b,c,d):
    print(a,b,c,d)
fun(a=1,b=2,c=3,d=4)       # 1 2 3 4
fun(1,b="B",c=3,d=6)    # 1 B 3 6
fun(a=1,b=3,5,4)           # SyntaxError: positional argument follows keyword argument

'''

"""
# COMBINATION OF BOTH / AND *

def check(a,b,/,c,*,d):
    print(a,b,c,d)
check(1,2,3,d=4)         # 1 2 3 4
# check(1,b=2,4,c=4)             #  SyntaxError
check(c=3,4,d=7,9)              #   SyntaxError
# check(3,5,c=2,d=4)

"""




"""
# DEFAULT ARGUMENT

def addition(a=0,b=0,c=0):
    print(a+b+c)
addition(1)
addition(1,2)
addition(1,2,3)

"""


#   LOCAL VARIABLE DECLARE INSIDE THE FUNCTION

'''
def check():
    a=100       # local variable
    print(a)
check()

'''

# How to print local variable outside : ---> using return keyword

"""
def check():
    a=100
    return a
print(check())

"""


# GLOBAL VARIABLE : CAN ACCESS OUTSIDE THE FUNCTION AS WELL AS INSIDE THE FUNCTION

'''
name = "PYTHON"
def test():
    print(name)
test()
print(name)

'''


# Modification global variable outside

"""
name=100
def test():
    print(name)
test()
name=name+300
print(name)

"""


# global variable modification inside the function  : --> we have to global keyword

'''
# case : 1

name=100
def test():
    name=name+600
    print(name)    # UnboundLocalError: cannot access local variable 'name' where it is not associated with a value
test()
print(name)

'''

"""
# case : 2

name=100
def test():
    global name
    name=name+600
    print(name)
test()
print(name)

"""

# case : 1

'''
x=100   # global declaration
def outer():
    y=200
    print(x)
    def inner():
        z=300
        print(x)
    inner()
    print(x)
outer()
print(x)

'''

# case : 2

"""
x=100
def outer():
    y=200
    print(y)
    def inner():
        z=300
        print(y)
    inner()
    print(y)
outer()
print(y)      # NameError: name 'y' is not defined

"""


# case : 3

'''
x=100
def outer():
    y=200
    def inner():
        z=300
        print(z)
    inner()
    print(z)  # NameError: name 'z' is not defined
outer()
print(z)     # NameError: name 'z' is not defined

'''


#   NON LOCAL VARIABLES MODIFICATION

"""
x=100
def outer():
    y=200
    def inner():
        nonlocal y
        y=y+800
        print(y)
        z=3000
    inner()
outer()

"""

#   Function programs examples


# 1 : wap to perform addition and subtraction if "a" is greater than "b" return sum else return difference

"""
def add(a,b):
    if a>b:
        return a-b
    else:
        return a+b
print(add(70,40))
print(add(30,60))
print(add(50,50))

"""


"""
# 2: waf to check string is palindrome or not (take user input)

def palindrome():
    s=eval(input("Enter any string : "))
    if s==s[::-1]:
        print("Its a palindrome")
    else:
        print("Its not a palindrome")
palindrome()

"""


# 3 : wap to return length of variable keywords arguments

'''
def length(**kwargs):
    return len(kwargs)
print(length(a=1,b=2,c=3))
'''


# 4.wap to return length of the variable positional arguments

"""
# s=eval(input("Enter positional arguments : "))
def length(*args):
    print(len(args))
length(1,2,3,4,5,6)

"""

# 5.waf to search for character in a given string and return corresponding index
#   string="coding part is done"

'''
string="coding part is done"
def String1():
    s=eval(input("Enter any character from string : "))
    for i in enumerate(string):
        if s in string:
            print(s[i])
String()
'''

'''
# for loop
string="coding part is done"
s=eval(input("Enter any character from given string : "))
for i in string:
    if s in string:
        print(s[i],end=" ")

'''

# 6.wap to squaring of the element in the given list
# l=[1,2,3,4,5]

# l=[1,2,3,4,5]
# l2=[]
# for i in l:
#     l2.append(i**2)
# print(l2)

'''
l=[1,2,3,4,5]
def square():
    for i in l:
        print(i**2,end=" ")
square()
'''

"""
# 7.wap to fetch last digit number

n=eval(input("Enter any number : "))
def func(n):
    return n%10
print(func(n))

"""


# 8.wap to read 3 numbers from the user,first two numbers should be added and the
# result of addition should be subtracted by third number

'''
n1=eval(input("Enter first number : "))
n2=eval(input("Enter second number : "))
n3=eval(input("Enter third number : "))
def func():
    add=n1+n2
    # sub=n3-add
    sub=add-n3
    return add ,sub
print(func())

'''


# 9.wap to find square,cube,square root(0.5) and cube root(1.333) of a number

'''
import math
n=eval(input("Enter any number : "))
def operations():
    a=n**2
    b=n**3
    c=math.sqrt(n)
    # d=n**1.33
    d=math.cbrt(n)
    return a,b,c,d
print(operations())

'''


# 10.wap to check the given characters is alphabets or digit or special characters

"""
chr=eval(input("Enter any character : "))
def func():
    if chr.isalpha():
        print("Its an alphabet")
    elif chr.isdigit():
        print("Its a digit")
    else:
        print("Its a special character")
func()
"""


# 11.wap to check given iterable is a sequence,if it is a sequence reverse it,if
# not add one extra element to the iterable

'''
s=eval(input("Enter any collection data type : "))
def collection():
    if isinstance(s,(str,list,tuple)):
        print(s[::-1])
    else:
        l=[]
        l.append(s)
        print(l)
collection()
'''

# 12.write a function to print the below output func("TRACXN",1)
#should print RCN

"""
s="TRACXN"
def func():
    for i in range(1,len(s),2):
        # if s[i]%2==0:
            print(s[i],end="")
func()

"""
'''
s="TRACXN"
def val(a,b):
    return a[b::2]
print(val("TRACXN",1))
'''



# 13.write a function to print the below output func("TRACXN",0)
#should print TAX

'''
s="TRACXN"
def func():
    for i in range(0,len(s),2):
        # if s[i]%2==0:
            print(s[i],end="")
func()

'''

'''
def val(a,b):
    return a[b::2]
print(val("TRACXN",0))
'''


# 14.A function take variable number of positional arguments
#    as input. how to check if the arguments are more than 5.

'''
# s= eval(input("Enter positional arguments : "))
def greater(*args):
        if len(args)>5:
            print("Arguments more than 5")
        else:
            print(args)
greater(1,2,3,4)
greater(1,2,3,4,5,6,7)
'''

# 15.WAF to reverse any iterable without using reverse function

'''
s=eval(input("Enter any iterable : "))
def reverse():
    if isinstance(s,(str,list,tuple,set,dict)):
        return s[::-1]
print(reverse())

'''



# 16.waf to return a dictionary with characters and ascii value pair

#
# s="programming"
# d={}
# for i in s:
#     d[i]=ord(i)
# print(d)

'''
s = "programming"
def dictfunc():
    # s = "programming"
    d={}
    for i in s:
        d[i] = ord(i)
    print(d)
dictfunc()
'''

# 17.waf to reverse a iterable if you are passing string or list or tuple else print type of the data

'''
l=eval(input("Enter any data : "))
def rev():
    if isinstance(l,(str,list,tuple)):
        a=l[::-1]
        print(a)
    else:
        print(type(l))
rev()
'''







# 28-JAN-25

# Function programs


# 1.wap to perform addition and subtraction if "a" is greater than "b" return sum else return difference

"""
# a=eval(input("Enter first number : "))
# b=eval(input("Enter second number : "))
# a=456
# b=254
def add(a,b):
    if a>b:
        # return a+b
        print(f"addition of {a} and {b} is ",a+b)
    else:
        # return a-b
        print(f"substraction of {a} and {b}",a-b)
add(766,456)
add(456,876)
# print(f"addition of {a} and {b} is ",a+b)
# print(f"substraction of {a} and {b}",a-b)

"""


# 2.waf to check string is palindrome or not (take user input)

"""

s=eval(input("Enter any string : "))
def pal():
    if s==s[::-1]:
        print(f" The entered string {s} is palindrome")
    else:
        print(f" The entered string {s} is not palindrome")
pal()

"""


# 3.wap to return length of variable keywords arguments  (with and without using)

"""

def func(**kwargs):
    print(len(kwargs))
func(a=1,b=2,c=3)
func(x=1)

"""

# 4.wap to return length of the variable positional arguments  (with and without using)

"""
cnt=0
def func(*args):
    print(len(args))
    # cnt=cnt+1
func(66,65,87,98)
func(33,22,55,87,1,2,3)
func(22,33,44)

"""

# 5.waf to search for character in a given string and return corresponding index

"""

s="coding part is done"
def func():
    s1 = eval(input("Enter any character from the given string : "))
    for i in enumerate(s):
        # print(i,end=" ")
        if s1 in s:
            print(s[i])
func()

"""


# 6.wap to squaring of the element in the given list

"""
l1=[1,2,3,4,5]
# l2=[]
def squaring(l1):
    # l2=[]
    for i in l1:
        print(i**2,end=" ")
squaring([1,2,3,4,5])
"""


# 7.wap to fetch last digit number

"""
n=eval(input("Enter any number : "))
def lastdigit():
    print(n%10)
lastdigit()

"""


# 8.wap to read 3 numbers from the user,first two numbers should be added and the result of addition should be subtracted by third number

"""
n1=eval(input("Enter first number : "))
n2=eval(input("Enter second number : "))
n3=eval(input("Enter third number : "))
def operation():
    add=n1+n2
    print(f"Addition of first two numbers is {add}")

    sub=add-n3
    print(f"Subtraction of addition and third number is {sub} ")
operation()

"""


# 9.wap to find square,cube,square root and cube root of a number

"""
n=eval(input("Enter any number : "))
def operations():
    square=n**2
    cube=n**3
    sqrt=n**0.5
    cbrt=n**0.33
    return square,cube,sqrt,cbrt
print(operations())

"""


# 10.wap to check the given characters is alphabets or digit or special characters

"""
c=eval(input("Enter any character : "))
def operation():
    if c.isalpha():
        print("Its alphabet")
    elif c.isdigit():
        print("Its a digit")
    else:
        print("Its a special character")
operation()

"""



# 11.wap to check given iterable is a sequence,if it is a sequence reverse it,if not add one extra element to the iterable

"""
s=eval(input("Enter any collection data type : "))
def collection():
    if isinstance(s,(str,list,tuple)):
        print(f"Reverse of {s} is ",s[::-1])
    else:
        n=eval(input("Enter extra element that u want to add : "))
        x=s.add(n)
        return x
collection()

"""


# 12.write a function to print the below output -----> func("TRACXN",1)
#should print RCN

"""
s="TRACXN"
def func():
    for i in range(1,len(s),2):
        print(s[i],end="")
func()

print()

s="TRACXN"
def val(a,b):
    return a[b::2]
print(val("TRACXN",1))

"""


# 13.write a function to print the below output ---- > func("TRACXN",0)
#should print TAX

"""

def val(a,b):
    return a[b::2]
print(val("TRACXN",0))

print()

s="TRACXN"
def val():
    for i in range(0,len(s),2):
        print(s[i],end="")
val()

"""


# 14.A function take variable number of positional arguments as input. how to check if the arguments are more than 5.

"""
def positional(*args):
    if len(args)>5:
        print("Arguments are more than 5")
    else:
        print("Arguments are less than 5")
positional(2,33,44,11,66,77,88,99)
positional(1,2,3)

"""


# 15.WAF to reverse any iterable without using reverse function

"""
n=eval(input("Enter any iterable : "))
def itr():
    if isinstance(n,(str,list,tuple,set,dict)):
        print(n[::-1])
itr()

"""


# 16.waf to return a dictionary with characters and ascii value pair

"""
s=eval(input("Enter any string : "))
def dictionary():
    d={}
    for i in s:
        d[i]=ord(i)
    print(d)
dictionary()

"""



# 17.waf to reverse a iterable if you are passing string or list or tuple else print type of the data

"""
n=eval(input("Enter the iterable : "))
def reverse():
        if isinstance(n,(str,tuple,list)):
            print(n[::-1])
        else:
            print(type(n))
reverse()

"""










#   generators
'''

a=[1,2,3,4,5,6]
def operations(a):
    for i in a:
        yield i**2
# print(list(operations([1,2,3,4,5,6])))

x=operations([1,2,3,4,5,6])
print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))

'''












'''

Python : Core Python( data types, Loops, Functions), Exception Handling,
         OOPS, Decorators and Generators, File Handling,Lambda, map, filter functions,
         Regular Expressions, Memory management in python

SQL :  SQL Query writing , Data filtering and sorting, Joins and Relationships,
       Group functions, subquery and nested subquery, set operations, Constraints

'''


