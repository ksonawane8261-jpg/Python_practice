# 1.write a decorator function that prints "HELLO
# EVERYONE" message before execute any function
"""
def outer(func):
    def inner(*args,**kwargs):
        print("HELLO EVERYONE")
        func(*args,**kwargs)
    return inner
@outer
def func():
    print("We are writing Decorator function")
func()
# output :
# HELLO EVERYONE
# We are writing Decorator function
"""



# 2.write a decorator function to print main
# function name before executing any decorator function
"""
def outer(func):
    def inner(*args,**kwargs):
        print(f"Main function is : {func.__name__}")
        func(*args,**kwargs)
    return inner
@outer
def add(a,b):
    print(a+b)
add(20,40)

# output :
# Main function is : add
# 60
"""


# 3.write a decorator which inputs 5 seconds of
# delay before executing any decorator function
"""
import time
def outer(greet):
    def inner(*args):
        print("Waiting for 5 seconds before executing main function")
        time.sleep(5)
        greet(*args)
    return inner
@outer
def greet(name):
    print(f"Hello, {name}")
greet("Komal")
# output :
# Waiting for 5 seconds before executing main function
# Hello, Komal
"""


# 4.write a decorator function calculate the
# execution time of any function
"""
import time
def outer(func):
    def inner(*args):
        start=time.time()
        func(*args)
        end=time.time()
        total_time=end-start
        print(f"Total time taken to execute {func.__name__} is {total_time}")
    return inner
@outer
def func():
    time.sleep(3)
    print("Learning decorator concept")
func()
# output : 
# Learning decorator concept
# Total time taken to execute func is 3.0006651878356934
"""


# 5.wadf to check if the 1st arguments is lesser than 2nd argument if then
# swap them and perform division but the condition is you should not modify
# the original function

# def outer(division):
#     def inner(a,b):
#         if a<b:
#             a,b=b,a
#             print("After swapping the numbers")
#             division(a,b)
#     return inner
# @outer
# def division(a,b):
#     print(a/b)
# division(225,5)
# division(20,5)

"""
def Outer(division):
    def inner(a,b):
        if a<b:
            a,b=b,a
            print("After swaping the numbers")
            division(a,b)
    return inner
@Outer
def division(a,b):
    print(a/b)
division(10,20)
division(40,60)
# output : 
# After swaping the numbers
# 2.0
# After swaping the numbers
# 1.5
"""


# 6.wadf to add 2 numbers and display the message
# before "i am doing addition operation" after
# performing print the message "addition operation is done"
# o/p--->i am doing addition operation"
# value
# "addition operation is done

"""
def outer(Addition):
    def inner(a,b):
        print("I am performing addition operation")
        Addition(a,b)
        print("Addition operation is Done")
    return inner
@outer
def Addition(a,b):
    print(a+b)
Addition(34,56)
# output :
# I am performing addition operation
# 90
# Addition operation is Done
"""



# 7.create a decorator to return only positive output from any subtraction
"""
def outer(subtract):
    def inner(a,b):
        sub=subtract(a,b)
        return abs(sub)
    return inner
@outer
def subtract(a,b):
    return a-b
print(subtract(20,40))
print(subtract(45,55))
# output :
# 20
# 10
"""


# 8.create a decorator which counts the number of function calls
"""
def outer(func_cnt):
    cnt=0
    def inner(*args):
        nonlocal cnt
        cnt=cnt+1
        print(f"The function {func_cnt.__name__} is called {cnt} times")
        func_cnt(*args)
    return inner
@outer
def func_cnt():
    print("We are calling function")
func_cnt()
func_cnt()
func_cnt()
# output : 
# The function func_cnt is called 1 times
# We are calling function
# The function func_cnt is called 2 times
# We are calling function
# The function func_cnt is called 3 times
# We are calling function
"""


# 9.wap to sum of the positional arguments and get
# the length of the keywords arguments
"""
#error
def outer1(arg_sum):
    def inner1(*args):
        print(f"The sum of Positional Arguments is : {sum(args)}")
        arg_sum(*args)
    return inner1
@outer1
def outer2(arg_sum):
    def inner2(**kwargs):
        print(f"Tje length of Keyword Argument is : {len(kwargs)}")
    return inner2
@outer2
def arg_sum(*args,**kwargs):
    print("Calculating sum of positional argument and length of keyword argument")
arg_sum(1,2,3,a=4,b=5)
"""


# 10.write a decorator function to print the type
# of datatype before performing the action
"""
def outer(dtype):
    def inner(*args):
        for i in args:
            print(type(i))
    return inner
@outer
def dtype(*args):
    print("Data Type of variables")
dtype(1)
dtype("hii")
dtype([4,5,6,7])
# output :
# <class 'int'>
# <class 'str'>
# <class 'list'>
"""


# 11.write a decorator operation on the given
# number and the condition is A>B then perform
# multiplication in decorator function else cube it in decorator
"""
def outer(func):
    def inner(A,B):
        if A>B:
            print(f"The Multiplication of {A} and {B} is : {A*B}")
        else:
            print(f"The cube of {A} is {A**3} and {B} is {B**3}")
        func(A,B)
    return inner
@outer
def func(A,B):
    print("Performing operations on numbers")
func(4,7)
func(8,3)
# output :
# The cube of 4 is 64 and 7 is 343
# Performing operations on numbers
# The Multiplication of 8 and 3 is : 24
# Performing operations on numbers
"""


# 12.create a decorators to which prints name of
# called main function and counts the function calls

"""
def outer(count):
    cnt=0
    def inner():
        nonlocal cnt
        cnt=cnt+1
        # print(f"The name of function is : {count.__name__}")
        count()
        print(f"The function name is {count.__name__} and it is called {cnt} times")
    return inner
@outer
def count():
    pass
count()
count()
# output :
# The function name is count and it is called 1 times
# The function name is count and it is called 2 times
"""


# 13.create a decorators to which prints names of
# called functions and checks the number is even or odd

"""
def outer(even_odd):
    def inner(n):
        print(f"The name of the function is {even_odd.__name__}")
        if n%2==0:
            print(f"Number {n} is even")
        else:
            print(f"Number {n} is odd")
            even_odd(n)
    return inner
@outer
def even_odd(n):
    print("Checking whether number is even or odd")
even_odd(3)
even_odd(6)
# output :
# The name of the function is even_odd
# Number 3 is odd
# Checking whether number is even or odd
# The name of the function is even_odd
# Number 6 is even
"""


# 14.create a decorator which delays its execution as per user input

"""
from time import sleep
def outer_most(seconds):
    def outer(func):
        def inner(*args,**kwargs):
            print(f"The function {func.__name__} is delay its execution for {seconds}")
            sleep(seconds)
            func(*args,**kwargs)
        return inner
    return outer
@outer_most(3)
def func():
    print("Delayed Time")
func()
# output :
# The function func is delay its execution for 3
# Delayed Time
"""


# 15.write a multilevel decorator to login some message
"""
def outer1(emp):
    def inner1(*args):
        print("I am done login")
        emp(*args)
    return inner1
def outer2(emp):
    def inner2(*args):
        print("I already registered")
        emp(*args)
    return inner2
@outer1
@outer2
def emp(name,email):
    print(f"Employee name is {name} and email is {email}")
emp("Komal","komal123@gmail.com")

# output :
# I am done login
# I already registered
# Employee name is Komal and email is komal123@gmail.com
"""


# 17.WADF TO DELAY FOR 3 SECONDS AND DISPLAY THE NAME, DELAY FOR 3 SECONDS AND
# DISPLAY EMAIL ADDRESS ,DELAY FOR 3 SECONDS AND DISPLAY PHONE NUMBER
"""
from time import sleep
def outer_most(a):
    def outer(func):
        def inner(*args):
            sleep(3)
            func(*args)
        return inner
    return outer
@outer_most("name")

def name(name):
    print(name)
name("Amit")
@outer_most("email")
def email(email):
    print(email)
email("amit123@gmail.com")

@outer_most("Mobile number")
def phno(number):
    print(number)
phno(3576753868)

# output :
# Amit
# amit123@gmail.com
# 3576753868
"""


# or

"""
from time import sleep
def outer(func):
    def inner(*args):
        sleep(3)
        func(*args)
    return inner
@ outer
def display_name():
    sleep(3)
    name=eval(input("Enter name : "))
    print("Employee name is : ",name)
display_name()
@outer
def display_email():
    sleep(3)
    email=eval(input("Enter email : "))
    print("Employee email is : ",email)
display_email()
@outer
def display_phno():
    sleep(3)
    phno=eval(input("Enter phone number : "))
    print("Employee Mobile number is : ",phno)
display_phno()
"""


# 18 using 3 decorators show me one example
