
# ********************************        DECORATORS       **************************

"""
DEF --> Adding a functionality without changing the main source code or main function we can do the modification is called decorators
        OR
    --> A decorator is a function which takes another function as an argument, add some extra functionalities
        and return another function without altering the source code  of the original function

META Programming :
-->  Decorators are also called as META Programming
   Because using one part of program  we tries to modify another part of the program at compile time

            ******** General Structure of Decorator  *************

1 --> A decorators function must be nested function were in the outer function must take only one argument which is  always pointing to main fuction(Decorator Function Address)
2 --> The nested or inner function must take variable number of arguments
3 --> The outer function must return the nested or inner function address
4 --> The parameters of the outer function should be called inside the nested function

# --> A Delay Decorator is a function that pauses execution before calling the actual function
"""
# import time

# SYNTAX :

'''
def outer(mainfunction):
    def inner(*args,**kwargs):
        print("Modified main function")
        mainfunction(*args,**kwargs)
    return inner
@outer
def mainfunction():
    statements
    return statement
print(mainfunction(arguments))
'''


# Syntax for parameterized decorator
"""
def outer_most(parameter):
    def outer(func):
        def inner(*args,**kwargs):
            statement
            func(*args,**kwargs)
        return inner
    return outer
@outer_most(statement)
def main_func():
    statement
main_func()

"""

# Examples:

'''
# 1 WADF TO CHECK IF THE 1ST ARGUMENT IS LESSER THAN 2ND ARGUMENT  IF THEN SWAP THEM AND PERFORM DIVISION BUT 
#    THE CONDITION IS YOU  SHOULD NOT MODIFY THE ORIGINAL FUNC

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
# output : After swaping the numbers
# 2.0

'''

'''
def outer(func):            #func= div
    def inner(a,b):         #a---> 2 , b ----> 4
        if a<b:             #2<4 (True)
            a,b=b,a         #2,4=4,2
        return func(a,b)    #a=4,b=2
    return inner
@outer              # outer=div
def div(a,b):               #a=4,b=2          #a,b ----> parameters
    print(a/b)
div(2,4)

#4/2----> 2.0
#2,4 ----> arguments
'''



'''
Explanation of the program : 

1 : def outer : will be execute first --> memory address will be created

2 : @outer    : Internally it will work like outer(div) --< without mentioning @outer it will execute only 
                mainfunction
                So it is mandatory to write @outer between decorator and main function

3 : def div() : after @outer main function will be executed --> main function will parallely create memory address
                and again it will invoke inner function
                
4 : outer()   : called outer () --> controller will go to inside 

5 : def inner() : Memory address will be created and it will return this address to the func which made it call

6 : div i.e main function :   inner() address

7 : div(a,b) : next we will call the div(2,4) --> Internally invoking the inner func and a=2,b=4

8 : if a<b : 2<4   If True

9 : It got swapped : 2,4 = 4,2 

10 : func(4,2) : called so it will invoke main function() --> div(4,2)

11 : div(4,2) : Then it will perform the statement inside the main function --> div() --> a/b --> 4/2 --> 2.0
 
 
 NOTE : div() --> inner function will get invoked
        func() --> The main function will get invoked
'''



#2. WADF TO ADD 2 NUMBERS AND DISPLAY THE MESSAGE BEFORE AND AFTER PERFORMING THE ADDITION
'''
def outer(add):
    def inner(a,b):
        print("Performing addition operation")
        add(a,b)
        print("Addition operation done")
    return inner
@outer
def add(a,b):
    print(a+b)
add(10,20)

# output : Performing addition operation
# 30
# Addition operation done
'''


# explanation of the above program:---->

""" 
1. def addition -----> address is get created  
2. @addition - add = addition(add) 
3. func= add 
4. addition () -----> calling -----> control will 
go inside the addition ()  
5. def inner() ------> memory address will be 
created and it will return to the func which 
called it  
6. add = inner() address  
7. add() ----> called ----> internally it is 
invoking the inner func() 
8. all the values you passed when calling the add 
() will go store in the inner (*args) 
9. next it will print "in performing addition" 
10. next we are calling the func(*args) ------> 
func== add() 
11. add(*args) ----> it will perform sum of all 
the arguments it is getting stored in variable 
"c" 
12. printing c ----> addition of all the 
arguments  
13. controller will go inside the inner() and it 
will print the next line which is "addition 
performed" 
note - add() it will invoke inner func() 
when you call the func() the main 
function will get invoked   
"""



#3. CREATE A DECORATOR TO RETURN ONLY POSITIVE OUTPUT FROM ANY SUBTRACTION
'''
def outer(sub):
    def inner(*args,**kwargs):
        res=sub(*args,**kwargs)
        # return res
        return (abs(res))
    return inner

@outer
def sub(a,b):
    return a-b
print(sub(-20,2))
print(sub(20,45))  # 20-45   -20-20
print(sub(-40,-40))  # 20-45   -20-20  -2-2  -40-(-40)

# output : 22
# 25



# explanation of the above program:---->
""" 
#res = 
1. def outer () ----> memory address will be 
created  
2. @outer - sub = outer(sub) 
3. func == sub 
4. outer() -----> will be called ---> controller 
will go inside  
5. def inner () ----> memory address will be 
created and it will return to the func which made 
it call  
6. sub = inner () address  
7. sub(-20,2)----> sub() will invoke inner 
func(args = -20 , 2) 
8. func() called ----> it will invoke main 
function ---> sub(-20,2) 
9. it will perform the action ---> a-b ----> -20-2----> -22 , 
since you are returning the value  
10 . it will go and stores in res  
11. abs(-22)---> 22   -----> res it will come to 
the main function and print it out 
"""


#4. WAP TO CREATE A DECORATOR FUNCTION THAT
# MEASURES THE EXECUTION TIME OF THE FUNCTION AND PRINT IT


import time
def outer(func):
    def inner():
        start=time.time()
        print("Hello")
        func()
        end=time.time()
        res=end-start
        print(f"Execution time required for program will be {res}")
    return inner
@outer
def func():
    time.sleep(2)
    print("Total execution time")
func()

# output : Hello
# Total execution time
# Execution time required for program will be 2.001371383666992

'''


#4. WAP TO CREATE A DECORATOR FUNCTION THAT MEASURES
# THE EXECUTION TIME OF THE FUNCTION AND PRINT IT

"""
import time
def outer(func):
    def inner():
        start= time.time()   #current laptop time
        func()
        end = time.time()    # take the laptop time #func is called #again it will
        execution_time = end-start
        print(f"{func.__name__} took {execution_time} seconds")
    return inner
@outer
def display():
    time.sleep(3)
    for i in range(1,10):
        pass
display()
# output : display took 3.0004043579101562 seconds
"""


# explanation of the above program:---->
""" 
1. def outer () ----> memory address will be 
created  
2. @outer - display= outer(display) 
3. func == display 
4. outer() -----> will be called ---> controller 
will go inside  
5. def inner () ----> memory address will be 
created and it will return to the func which made 
it call  
6. display = inner () address  
7.display() ---> is been called so it will invoke 
the inner function  
8. once the controller comes inside the inner 
func()--->start= time.time()   #current laptop 
time it will take and store it in start variable  
9. func() ---> called so it will invoke the main 
func 
10. before executing the statements inside the 
main function it is sleeping for 3 seconds  
11. for loop will execute ----> then end = 
time.time() again it will take the laptop time 
and store it in end variable 
12. execution time - end - start ----> it will  
give the execution time 
13.  func.__name__   ----> here we have used 
__name__ magic method because we want the 
function name  
"""



#5. WRITE A DECORATIVE FUNCTION TO PRINT THE TYPE  OF DATA TYPE BEFORE PERFORMING THE ACTION

'''
def outer(dtype):
    def inner(*args,**kwargs):
        for i in args:
            print(type(i))
        dtype(*args,**kwargs)
    return inner
@outer
def dtype(*args):
    print("Datatype")
dtype(2,"hii")

'''
# explanation of the above program:---->

""" 
1. def outer () ----> memory address will be 
created  
2. @outer - display= outer(display) 
3. func == display 
4. outer() -----> will be called ---> controller 
will go inside  
5. def inner () ----> memory address will be 
created and it will return to the func which made 
it call  
6. display = inner () address  
7. display() ----> call and arguments will be 
passed (2,3) and internally it is invoking the 
inner func() arguments will be stored in *args 
8. for i in args ---> it will traverse inside the 
args which will be in tuple form 
9. next it will print the type of (i)  
10. func is called which will invoke the display 
func() 
11. it will come inside the func and it will sum 
the args ---->(2,3) 

 """

# 6 : WADP To sum the positional arguments and get the length of the keyword argument
#error
'''
def outer(func):
    def inner(*args,**kwargs):
        func(*args,**kwargs)
    return  inner()
@outer
def func(*args,**kwargs):
    print(f"Total sum of Positional arguments is : {sum(args)}")
    print(f"Total length of keyword argument is : {len(kwargs)}")
func(1,2,3)
'''


#7. WADF TO DO ARITHMETIC OPERATIONS ON THE GIVEN NUMBER AND THE CONDITION IS  A>B THEN PERFORM
# MULTIPLICATION IN DECORATOR FUNCTION  ELSE CUBE IT IN DECORATOR
'''
def outer(func):
    def inner(a,b):
        if a>b:
            print(f"Performing multiplication {a*b}")
        else:
            print(f"Performing cube of the number {a**3}, {b**3}")
        func(a,b)
    return inner
@outer
def func(a,b):
    print(f"Performing addition {a+b}")
    print(f"Performing substraction {a-b}")
func(5,3)
func(4,8)
'''




# ******* by using single decorator we can execute multiple main function  ***********

'''
def outer(func):
    def inner(*args):
        print("Operations")
        func(*args)
    return inner
@outer
def add(a,b):
    print(a+b)
add(3,5)

@outer
def sub(a,b):
    print(a-b)
sub(10,4)

@outer
def mul(a,b):
    print(a*b)
mul(6,4)

# output :
# Operations
# 8
# Operations
# 6
# Operations
# 24

'''


"""
import time
def outer(func):
    def inner(*args):
        time.sleep(3)
        print("Operations")
        func(*args)
    return inner
@outer
def add(a,b):
    print(a+b)
add(3,5)

@outer
def sub(a,b):
    print(a-b)
sub(10,4)

@outer
def mul(a,b):
    print(a*b)
mul(6,4)

"""



# ****** by using multiple decorator we can execute single main function

"""
def outer(func):
    def inner(*args,**kwargs):
        print("*************************")
        func(*args,**kwargs)
    return inner
def outer1(func):
    def inner1(*args,**kwargs):
        print("#########################")
        func(*args,**kwargs)
    return inner1
@outer
@outer1
def greet():
    print("Welcome to all")
greet()
# output :
# *************************
########################
# Welcome to all

"""



# ********* by using multiple decorators we can execute multiple main functions ***********
'''
def outer(func):
    def inner(*args,**kwargs):
        print("*************************")
        func(*args,**kwargs)
    return inner
def outer1(func):
    def inner1(*args,**kwargs):
        print("#########################")
        func(*args,**kwargs)
    return inner1
@outer
@outer1
def greet():
    print("Welcome to all")
greet()

@outer
@outer1

def func():
    print("Fun day")
func()

# output :
# *************************
########################
# Welcome to all
# *************************
#########################
# Fun day

'''



"""
# ************** Parametrized decorator ***************

# Syntax :

def outer_most(parameter):
    def outer(func):
        def inner(*args,**kwargs):
            statement
            func(*args,**kwargs)
        return inner
    return outer
@outer_most(statement)
def main_func(parameter):
    statement
main_func(arguments)

"""


# Example :

'''
def outer_most(a):
    def outer(func):
        def inner(*args,**kwargs):
            print(a)
            func(*args,**kwargs)
        return inner
    return outer

@outer_most("Addition Operation")
def add(a,b):
    print(a+b)
add(10,4)

@outer_most("Subtraction Operatio")
def sub(a,b):
    print(a-b)
sub(30,15)

@outer_most("Multiplication Operation")
def mul(a,b):
    print(a*b)
mul(4,6)

# output : Addition Operation
# 14
# Subtraction Operatio
# 15
# Multiplication Operation
# 24

'''




# 6 : create a decorator to return only positive out from any subtraction

"""
def outer(sub):
    def inner(*args,**kwargs):
        res=sub(*args,**kwargs)
        # return res
        return (abs(res))
    return inner
@outer
def sub(a,b):
    return a-b
print(sub(-20,2))
print(sub(20,45))
# output : 22
# 25

"""



# 8 : create a decorator which counts the number of function calls

'''
def outer(func):
    cnt=0
    def inner(*args):
        nonlocal cnt
        cnt=cnt+1
        print(f"Function called for {cnt} times")
        func(*args)
    return inner
@outer
def func():
    print("function calling")
func()
func()
'''


# 9 : .wap to sum of the positional arguments and get the length of the keywords arguments

''' 
#Error
def outer(func):
    def inner(*args,**kwargs):
        print(f"Total sum of Positional arguments are : {sum(args)}")
        func(*args,**kwargs)
    return inner
@outer
def outer1(func):
    def inner1(*args,**kwargs):
        print(f"Total length of keyword arguments are {len(kwargs)}")
        func(*args,**kwargs)
    return inner1
@outer1
def func(*args,**kwargs):
    print("Calculating the sum and length of args and kwargs")
func(3,2,1,a=1,b=2,c=3)
'''


# 10.write a decorator function to print the type of datatype before performing the action

'''
def outer(dtype):
    def inner(*args):
        for i in args:
            print(type(i))
        dtype(*args)
    return inner
@outer
def dtype(*args):
    print("Datatype")
dtype(2,"hii")

# output : <class 'int'>
# <class 'str'>
# Datatype

'''


# 11.write a decorator operation on the given number and the condition is A>B then perform
# multiplication in decorator function else cube it in decorator
'''
def outer(func):
    def inner(a,b):
        if a>b:
            print(f"Multiplication : {a*b}")
        else:
            print(f"Cube of the number {a**3,b**3}")
            func(a,b)
    return inner
@outer
def func(a,b):
    print("Operation")
func(3,4)
func(6,3)
# output : Cube of the number (27, 64)
# Operation
# Multiplication : 18

'''


# 12.create a decorators to which prints name of
# called main function and counts the function calls

'''
def outer(func):
    cnt=0
    def inner(*args,**kwargs):
        nonlocal cnt
        cnt=cnt+1
        print(f"Function will be called for {cnt} times")
        func(*args,**kwargs)
    return inner
@outer
def func(*args,**kwargs):
    print("Counting number of times function will be called")
func()
func()
func()
#  output :
# Function will be called for 1 times
# Counting number of times function will be called
# Function will be called for 2 times
# Counting number of times function will be called
# Function will be called for 3 times
# Counting number of times function will be called

'''

# 7057686302 --> Promod

# 13.create a decorators to which prints names of
# called functions and checks the number is even or odd

'''
def outer(func):
    def inner(*args,**kwargs):
        print(f" function {func.__name__} is being called")
        if isinstance(args[0],int):
            if args[0]%2==0:
                print(f"The number {args[0]} is even")
            else:
                print(f"The number {args[0]} is odd")
        else:
            print("First argument is not an integer")
        func(*args)
    return inner
@outer
def func(*args):
    print("Function to check Even or Odd")
func(12)
func(11)

# output :  function func is being called
# The number 12 is even
# Function to check Even or Odd
#  function func is being called
# The number 11 is odd
# Function to check Even or Odd

'''


# 14.create a decorator which delays its execution as per user input

'''
from time import sleep
def outer_most(seconds):
    def outer(func):
        def inner(*args,**kwargs):
            print(f"The execution of {func.__name__} will be delayed for {seconds} seconds")
            sleep(seconds)
            func(*args,**kwargs)
        return inner
    return outer
@outer_most(3)
def func():
    print("Delayed time ")
func()
'''


# 15.write a multilevel decorator to log some message

'''
def outer1(func):
    def inner1(*args):
        print("I am logging")
        func(*args)
    return inner1
def  outer2(func):
    def inner2(*args):
        print("I have registered")
        func(*args)
    return inner2
@outer1
@outer2
def Emp(name,reg):
    print(name, reg)
Emp("amit","abc@gmail.com")

# output :
# I am logging
# I have registered
# amit abc@gmail.com
name=eval(input("Enter name : "))
reg=eval(input("Enter email id : "))
Emp(name,reg)
# output : Enter name : "komal"
# Enter email id : "abc@gmail.com"
# I am logging
# I have registered
# komal abc@gmail.com
'''


# 16.write a multilevel decorators to accept
# username and register number of employee
'''
def name(func):
    def inner(*args,**kwargs):
        print("I am logging")
        func(*args,**kwargs)
    return inner
def number(func):
    def inner2(*args,**kwargs):
        print("I have registered")
        func(*args,**kwargs)
    return inner2
@name
@number
def EMP(name,number):
    print(f"Login information : Name : {name}\n mob no : {number}")
EMP(name ="Amit",number=76543267)

# output :
# I am logging
# I have registered
# Login information : Name : Amit
#  mob no : 76543267

'''


# 17.WADF TO DELAY FOR 3 SECONDS AND DISPLAY THE
# NAME, DELAY FOR 3 SECONDS AND DISPLAY EMAIL ADDRESS ,
# DELAY FOR 3 SECONDS AND DISPLAY PHONE NUMBER

'''
from time import sleep
def outer_most(a):
    def outer(func):
        def inner(*args,**kwargs):
            sleep(3)
            print(a)
            func(*args,**kwargs)
        return inner
    return outer
@outer_most("Name")
def name(name):
    print(name)
name("Amit")
@outer_most("Email")
def mail(mail):
    print(mail)
mail("abc@gamil.com")
@outer_most("Mobile Number")
def phno(phno):
    print(phno)
phno(8765432987)
# outer :
# Name
# Amit
# Email
# abc@gamil.com
# Mobile Number
# 8765432987

'''
#  *****************    OR     ***************

'''
def outer(func):
    def inner(*args,**kwargs):
        sleep(3)
        func(*args,**kwargs)
    return inner
@outer
def display_name():
    name=eval(input("Enter employee name : "))
    print(f"Employee name is : {name}")
@outer
def display_email():
    email=eval(input("Enter Email : "))
    print(f"Employee Email : {email}")
@outer
def display_phno():
    phno=eval(input(f"Enter mobile number : "))
    print(f"Employee Mobile Number : {phno}")
display_name()
display_email()
display_phno()

# output : Enter employee name : "Naman"
# Employee name is : Naman
# Enter Email : "naman123@gmail.com"
# Employee Email : naman123@gmail.com
# Enter mobile number : 8765432187
# Employee Mobile Number : 8765432187

'''


#  WAP TO CREATE A DECORATOR FUNCTION THAT
# MEASURES  THE EXECUTION TIME OF THE FUNCTION AND PRINT IT
'''
from time import sleep
def outer(func):
    def inner():
        start=time.time()
        func()
        end=time.time()
        res=end-start
        print(f"Total time taken to execute main function will be {res}")
    return inner
@outer
def func():
    sleep(3)
func()

# output : Total time taken to execute main function will be 3.0004565715789795
'''



#  ******************    2. DELAY DECORATORS   ***********************

# --> A Delay Decorator is a function that pauses execution before calling the actual function


#1. WADF TO CHECK HOW MUCH TIME IT IS TAKING TO PERFORM EACH TASK I WILL BE PERFORM TWO TASK
'''
import time
def outer(func):
    def inner(*args,**kwargs):
        start=time.time()
        func(*args,**kwargs)
        end=time.time()
        print(end-start)
    return inner
@outer
def add(a,b):
    time.sleep(2)
    print(f"Addition of {a} and {b} is : {a+b}")
add(10,20)
@outer
def sub(a,b):
    time.sleep(3)
    print(f"Subtraction of {a} and {b} is : {a-b}")
sub(40,15)

# Addition of 10 and 20 is : 30
# 2.0008363723754883
# Subtraction of 40 and 15 is : 25
# 3.000377893447876
# Number of arguments passed to a function  : 5
# 15
'''

# 2. WADF TO DELAY FOR 3 SECONDS AND DISPLAY THE NAME  DELAY FOR 3 SECONDS AND
# DISP0LAY EMAIL ADDRESS DELAY FOR 3 SECONDS AND DISPLAY PHONE NUMBER
"""
import time
print(" ******** Employee Details  **********")
def outer(func):
    def inner(*args,**kwargs):
        time.sleep(3)
        func(*args,**kwargs)
    return inner
@outer
def display_name():
    res=input("Enter the employee name : ")
    print(f"Employee name : {res}")
display_name()

@outer
def display_email():
    res1=input("Enter employee email : ")
    print(f"Employee Email : {res1}")
display_email()

@outer
def display_phno():
    res2=input("Enter employee phone number : ")
    print(f"Employee phone number : {res2}")
display_phno()
"""


# 3. WAP TO CREATE A DECORATOR TO WHICH PRINTS THE NAME OF THE CALLED FUNCTION ALONG WITH IT
# SHOULD CHECK IF THE NUMBER IS EVEN OR ODD
"""
def outer(func):
    def inner(*args,**kwargs):
        print(f"The decorated function is {func.__name__}")
        res=func(*args,**kwargs)
        return res
    return inner
@outer
def display(n):
    if n%2==0:
        print("Number is Even")
    else:
        print("Number is odd")
display(10)
display(11)
"""


# 4 .wadf to count number of arguments passed to a function
'''
def outer(func):
    def inner(*args):
        print(f"Number of arguments passed to a function  : {len(args)}")
        func(*args)
    return inner
@outer
def add(a,b,c,d,e):
    print(a+b+c+d+e)
add(1,2,3,4,5,)
'''

# 5..wadf to input 5 seconds before executing function?
'''
from time import sleep
def outer(func):
    def inner(*args):
        sleep(5)
        print(f"Number of arguments passed to a function  : {len(args)}")
        func(*args)
    return inner
@outer
def add(a,b,c,d,e):
    print(a+b+c+d+e)
add(1,2,3,4,5,)
'''



#6. wap to print "Guys Respond" message before executing any function by using
#multiple calls.

from time import sleep
def outer(func):
    def inner(*args):
        print("Guys Respond")
        func(*args)
    return inner
@outer
def mul(a,b):
    sleep(3)
    print("Multiplication : ", a*b)
mul(2,3)

@outer
def division(a,b):
    sleep(3)
    print("Division : ", a/b)
division(10,5)

@outer
def add(a,b):
    sleep(3)
    print("Addition : ", a+b)
add(12,34)

@outer
def sub(a,b):
    sleep(3)
    print("Subtraction : ", a-b)
sub(40,23)
'''


# 7: .wadf to print a message "Enter OTP" to confirm "before doing Transaction and withdrawal.
'''
# def outer(func):
#     def inner(*args):
#         print("enter otp to confirm")
#         func(*args)
#     return inner
# @outer
# def withdrawal(amount):
#     print(f"you have withdrawal rs.{amount}")
# withdrawal(5000)
# 
# @outer
# def balance(amount):
#     print(f"The current balance is rs.{amount}")
# balance(10)
# 
# @outer
# def c_pin(pin):
#    print(f"successfully changed your pin {pin}")
# c_pin(1432) 
'''




# ***********************  Multiple Decorators *********************

# Example 1 :
'''
# def guys(func):
#     def inner(*args):
#         print("good morning guys")  # decorator func1
#         func(*args)
#     return inner
# 
# def student(func):
#     def wrapper(*args):  # func2
#         print("good night")
#         func(*args)
#     return wrapper
# 
# def python(func):
#     def display(*args):
#         print("its rainy day")
#         func(*args)
#     return display
# 
# @guys
# @student
# @python
# def greet():   #main function
#     print("good evening")
# greet()
# 
# def PIN(func):
#     def inner (*args):
#         Pin=eval(input("Enter PIN"))
#         func(*args)
#     return inner()
# 
# @PIN
# def Traction():
#     print("your cash is 200")
# 
# @PIN
# def Balance():
#     print("Your balance is 1000")
# 
# @PIN
# def Pin_Change():
#     print("PIN changed")
# '''


# Example 2 : write a multilevel decorators to accept username and register number of employee.
'''
# def log(func):
#     def inner(*args,**kwargs):
#         print("i am logging")
#         func(*args,**kwargs)
#     return inner
# 
# def register(func):
#     def wrapper(*args,**kwargs):
#         print("i have registered")
#         func(*args,**kwargs)
#     return wrapper
# @register
# def Employee(name,reg):
#     print(name,reg)
# name=eval(input("pass name:"))
# reg=eval(input("pass email id"))
# Employee(name,reg)
    # pass name:"rekha"
    # pass email id"rekha@143gmail.com"
# output:-->
# i am loggin
# i have registered
# rekha rekha@143gmail.com
'''





































'''
# class A:
#     a=100
# class B(A):
#     b=200
# class C(A):
#     c=300
# class D(B,C):
#     d=400
# d=D()
# # single
# # print(d.b)
# # print(d.d)
# # multiple
# d1=D()
# # print(d1.d)
# # print(d1.c)
# # print(d1.b)
# #multilevel
# d2=D()
# print(d2.d)
# print(d2.b)
# print(d2.a)
'''



# 1 :
# l=[1,2,3,4,5,6,7]
# k=3
# # new=[5,6,7,1,2,3,4]   # using slicing also using pop and add
# tmp1=l[0:k+1]
# tmp2=l[k+1::]
# tmp2.extend(tmp1)
# print(tmp2)       # [5, 6, 7, 1, 2, 3, 4]

# 2 :
# l2=[2,3,4,3,2,4,2]
# output will 2

# l2=[2,3,4,3,2,4,2,3,3]  # not matched --error
# cnt=0
# for i in l2:
#     if l2[i]==i:
#         cnt=cnt+1
# print(cnt)
#
# d={}
# for var in d:
#     if d[var]==max(d.values()):
#         print(var)

# t="([{{[]}}])" return true if all match otherwise falce
