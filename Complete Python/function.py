# 1 : Function to check string is palindrome or not
from netrc import netrc

from matplotlib.pyplot import eventplot
"""
def pal():
    s="level"
    if s==s[::-1]:
        print("Its palindrome")
    else:
        print("Not palindrome")
pal()
"""

# If we want to run same function for different input
# then we get input from user
'''
def pal_check():
    s = eval(input("Enter any string : "))
    if s==s[::-1]:
        print(" Palindrome")
    else:
        print("Not palindrome")
pal_check()
# output :
# Enter any string  : "level"
#  Palindrome
'''

# Here we get input from user but has drawback that we have to wait until
# user enter input data because of this it is time consuming
# So we go for parameterized function or function with arguments or parameters


# ****************** Function with argument / parameters  ***********************
'''
--> A function will accept argument / parameter in function declaration
--> When we call the function then it is mandatory to pass an argument or parameter to the function
--> The no of parameters declared in function declaration same 
    number of arguments we need to pass in function call
--> syntax :      def function_name(p1,p2,p3,....):
                        statement1
                        statement1
                        return data
                  function_name(a1,a2,a3,......)



# ********************* return keyword **********************

--> return is a keyword which is used to access local variable present inside the function to 
    to access outside the function then we go for "return" :keyword
--> To access and modify local variable outside the function we use return keyword
--> In function we can return single value and multiple values 
--> If return single value then it will be in the same type
--> If we return multiple values then it will be in tuple format
--> If function is not returning any value then by default it will return "None"
--> Values will be returned line where the function got called
--> Whatever function is returning we can access in two ways : 
    1 : store into a new variable
    2 : print the function directly

'''


# #example on returning and storing in a variable
'''
def add():
    a=10
    return a
print(add())  # 10 # returning and printing the function 
#or
new=add()
print(new)  # 10   3 returning and storing in a variable
'''

#example on without any return statement
'''
def add():
    a=20
res=add()
print(res)   # None
'''


#example on returning multiple values
'''
def add():
    a=10
    b=20
    c=30
    return a,b,c
print(add())     # (10, 20, 30) --> output in tuple format
'''


# ******************** Types of Arguments  *******************************

"""
Calling a function with different argument classified as below : 

1 : Normal function calling with argument / Positional argument

2 : Positional only argument  --> /

3 : Keyword only argument     --> *

4 : Combination of Positional only and Keyword argument only

5 : Combination of Keyword only and Positional argument only

6 : Variable Positional argument  ---> *args
  
7 : Variable Keyword argument     ---> **kwargs

8 : Combination of variable positional and variable positional argument

"""

#1.Normal function calling with argument
'''
def add(a,b):
    print(a+b)
# different ways to pass arguments
add(10,20)   # positional
add(a=40,b=30)     # keyword
add(50,b=60)    # combination
# output : 
# 30
# 70
# 110
'''



"""
2 : Positional Only Argument  --> denoted by /
--> It is denoted with forward slash( / )
--> If we specify ( / ) in function declaration at end of the parameter then that will accept only positional argumnets

"""

# Example :
'''
def mul(a,b,c,/):
    print(a*b*c)
mul(1,2,3) # 6
# mul(a=3,b=2,c=3)    # TypeError: mul() got some positional-only arguments passed as keyword arguments: 'a, b, c'
# mul(1,2,c=3)  # TypeError: mul() got some positional-only arguments passed as keyword arguments: 'a, b, c'
'''


"""
3 : Keyword only argument : 
--> It is denoted by *
--> If we specify ( * ) in function declaration at the beginning of the parameter  then that function will accept only keyword argument
--> we cant pass positional arguments
--> We can interchange the keyword argument when we are calling the function

"""

# Example
'''
def add(*,a,b,c):
    print(a+b+c)
add(a=22,b=33,c=44)  # 99
# add(12,b=23,c=34)    # TypeError: add() takes 0 positional arguments but 1 positional argument (and 2 keyword-only arguments) were given
# add(1,2,3)   # TypeError: add() takes 0 positional arguments but 3 were given
'''


"""
4 : Combination of positional only and keyword only argument
--> only positional denoted by / and only keyword denoted by *
--> always positional argument follows keyword argument
--> always "/" followed by "*" in function declaration

"""

# Example :
'''
def sum(a,b,/,*,c,d):
    print(a+b+c+d)
sum(1,2,c=3,d=4)  # 10
# sum(1,2,3,4)      # TypeError: sum() takes 2 positional arguments but 4 were given
# sum(a=10,b=20,c=30,d=40)  # TypeError: sum() got some positional-only arguments passed as keyword arguments: 'a, b'
# sum(a=11,b=22,33,44)   # SyntaxError: positional argument follows keyword argument
'''


"""
5 : Combination of keyword only and positional only argument
--> Combination of keyword only and positional only argument is not possible

"""

# Example :
'''
def div(*,a,b,c,d,/):
    print(a/b/c/d)
# div(a=10,b=5,30,40)    # SyntaxError: / must be ahead of *
div(a=10,b=20,c=30,d=40) # SyntaxError: / must be ahead of *
'''


"""
6 : Variable Positional Argument (*args):
--> When user dont know how many positional argument will pass when we call function in that case we go for variable positional argumnet
--> It is denoted with "*args" and specify in function declaration
--> It will accept any number of positional argument and it will store in tuple format
--> It will not accept keyword arguments
--> even if we can pass an empty argument then it will display as an empty tuple

"""
# Example :
'''
def sqr(*args):
    print(args)
sqr()                  # ()
sqr(2)                 # (2,)
sqr(3,4)         # (3, 4)
sqr(1,2,3,4,4,)  # (1, 2, 3, 4, 4)
'''


"""
7 : Variable Keyword argument (**kwargs)
--> When user dont know how many keyword argument will pass at the time of function call then we go for variable keyword argument
--> Denoted by **kwargs and specify in function declaration 
--> It will accept any number of keyword argument and it will store in "Dictionary" format
--> It will not accept positional arguments
--> Even if we pass empty arguments then it will return empty dictionary
"""

# Example :
'''
def cube(**kwargs):
    print(kwargs)
cube()             # {}
cube(a=1)          # {'a': 1}
cube(a=2,b=3)      # {'a': 2, 'b': 3}
cube(a=4,b=5,c=6)  # {'a': 4, 'b': 5, 'c': 6}
'''

"""
8 : Combination of variable positional and variable keyword argument(*args,**kwargs)
--> If user dont know how many positional and keyword arguments will pass when we do function call
    in that case we have variable positional and keyword only arguments
--> It will accept any no of positional and keyword argument and it will store in tuple and dictionary format respectively

"""

# Example :
'''
def expo(*args,**kwargs):
    print(args,kwargs)
expo()                              # () {}
expo(10,20,30,40,a=1,b=2,c=4) # {'a': 1}
expo(b=20,c=30)                     # {'a': 2, 'b': 3}
expo(11,22,33)                # {'a': 4, 'b': 5, 'c': 6}
# expo(11,n=56,45,78)
'''

# NOTE : If we pass " * " in function declaration then it will pack the iterable
# If we write " * " in function call then it will unpack the iterables

# Example on packing iterable :
'''
def wish(*args):
    print(args)
wish("gn","ge","gm")   # ('gn', 'ge', 'gm')
'''

# Example on unpacking the iterables
# 1 :
'''
def wish(*args):
    print(*args)
wish("gn","gn","gm")   # gn gn gm
'''

# Example 2 :
'''
l=[10,20,30]
def list_sum(a,b,c):
    print(a+b+c)
list_sum(*l)      # 60
'''


# Example 3 :
'''
s='hai'
def char(a,b,c):
    print(a,b,c)
char(*s)       # h a i
'''




# ***************** Default Parameter **********************
"""
--> A function declare with parameters but not passing any argument or number of arguments mismatched in function calling then it will throw error
--> We will declare a function wih default parameters or values for all the parameters declared in function
--> If the user pas the value to function then default values get overriden else it will take 
    It will take default value specified in a function and perform the operation
--> Default parameters should be assigned in function declration with equalto (=) operator   
--> Default values can be anything it totally depends on the program what to consider as a default value
--> syntax : 
    def func(var1=val, var2=val, var3=val,....):
        ...
    func(val1,val2,.....)
"""


# Example on without default arguments
'''
def add(a,b,c):
    print(a+b+c)
add(10)                # TypeError: add() missing 2 required positional arguments: 'b' and 'c'
add(10,20)       # TypeError: add() missing 1 required positional arguments: 'c'
add(10,20,30) # 60
'''

# Example with default parameter
'''
def add(a=0,b=0,c=0):
    print(a+b+c)
add()                  # 0
add(10)                # 10
add(10,20)       # 30
add(10,20,30) # 60
'''


# *************************      Function programs   **********************
# 1.wap to perform addition and subtraction if "a"
# is greater than "b" return sum else return  difference
'''
def add_sub(a,b):
    if a>b:
        return a+b
    else:
        return a-b
print(add_sub(20,10))   # 30
print(add_sub(30,40))   # -10
'''


# 2.waf to check string is palindrome or not (take user input)
'''
def pal_check():
    s = eval(input("Enter any string : "))
    if s==s[::-1]:
        print("Enter string is palindrome")
    else:
        print("Enter string is not palindrome")
pal_check()
# Enter any string : 'madam'
# Enter string is palindrome
'''


# 3.wap to return length of variable keywords
# arguments  (with and without using)
'''
def len_kwd(**kwargs):
    print(len(kwargs))
len_kwd(a=1,b=2,c=3,d=4)   # 4
len_kwd(x=11,y=23)         # 2
'''

# without inbuilt function
"""
def len_kwd(**kwargs):
    cnt=0
    for i in kwargs:
        cnt+=1
    return cnt
print(len_kwd(a=12,b=13))    # 2
"""


# 4.wap to return length of the variable positional
# arguments  (with and without using)
'''
def count_len(*args):
    print(len(args))
count_len(1,2,3,4,5,5,6)
'''

# without using inbuilt function
'''
def count_len(*args):
    cnt=0
    for i in args:
        cnt+=1
    return cnt
print(count_len(1,2,3,4,5))  # 5
print(count_len(45,78,56))   # 3
'''


# 5.waf to search for character in a given string
# and return corresponding index
'''
string="coding part is done"
def check_chr():
    s = eval(input("Enter any character from given string : "))
    for i in enumerate(string):
        if s in string:
            print(s[i])
check_chr()
'''
# print()
'''
string="coding part is done"
s = eval(input("Enter any character from given string : "))
for i in string:
    if s in string:
        print(s[i],end=" ")
'''


# 6.wap to squaring of the element in the given  list
'''
l=[1,2,3,4,5]
l1=[]
for i in l:
    print((l1.append(i**2)))
print(l1)    # [1, 4, 9, 16, 25]
'''

# print()

'''
l=[1,2,3,4,5]
def squ_swap(l):
    for i in l:
        print(i**2,end=" ")
squ_swap(l)    # 1 4 9 16 25
'''


# 7.wap to fetch last digit number
'''
n= eval(input("Enter any number : "))
def last_num():
    print(n%10)
last_num()
'''

# OR
'''
n= eval(input("Enter any number : "))
def last_num(n):
    return n%10
print(last_num(n))
'''


# 8.wap to read 3 numbers from the user,first two
# numbers should be added and the result of
# addition should be subtracted by third number
'''
n1=eval(input("Enter first number : "))
n2=eval(input("Enter second number : "))
n3=eval(input("Enter third number : "))
def operation():
    print(f"Addition of n1 {n1} and n2 {n2} is : {n1+n2}")
    print(f"Addition of n1 and n2 is subtracted from n3 : {n3-(n1+n2)}")
operation()
# output :
#Enter first number : 5
# Enter second number : 4
# Enter third number : 15
# Addition of n1 5 and n2 4 is : 9
# Addition of n1 and n2 is subtracted from n3 : 6
'''
# OR
'''
n1=eval(input("Enter first number : "))
n2=eval(input("Enter second number : "))
n3=eval(input("Enter third number : "))
def operation():
    add=n1+n2
    sub=add-n3
    return add,sub
print(operation())
# output :
# Enter first number : 5
# Enter second number : 4
# Enter third number : 15
# (9, -6)
'''


# 9.wap to find square,cube,square root and cube root of a number
'''
import math
def operations(a):
    squr=a**2
    cub=a**3
    sqroot=math.sqrt(a)
    cube_root=math.cbrt(a)    # a**1.33
    return squr,cub,sqroot,cube_root
print(operations(4))
# output : (16, 64, 2.0, 1.5874010519681994)
'''


# 10.wap to check the given characters is alphabets
# or digit or special characters
'''
s=eval(input("Enter any character : "))
def check_dtype():
    if isinstance(s,str):
        print(f"Character {s} is an Alphabet")
    elif isinstance(s,int):
        print(f"Character {s} is a Digit")
    else:
        print(f"Character {s} is Special Character")
check_dtype()
'''
# OR
'''
s=eval(input("Enter any character : "))
def check_dtype():
    if s.isalpha():
        print(f"Character {s} is an Alphabet")
    elif s.isdigit():
        print(f"Character {s} is a Digit")
    else:
        print(f"Character {s} is Special Character")
check_dtype()
# output :
# Enter any character : "k"
# Character k is an Alphabet
# Enter any character : "89"
# Character 89 is a Digit
# Enter any character : "#$"
# Character #$ is Special Character
'''


# 11.wap to check given iterable is a sequence,if
# it is a sequence reverse it,if not add one extra element to the iterable
'''
# c=eval(input("Enter any collection datatype : "))
def check_sequence(c):
    if isinstance(c,(str,list,tuple)):
        return f"Reverse of sequence : {c[::-1]}"
    else:
        # not sequence then add extra element depending on type
        if isinstance(c,set):
            c.add("extra")  # Add any element to set
        elif isinstance(c,dict):
            c["key"]="Extra_value"
        else:
            # for other iterables, convert to list and add element
            c=list(c)
            c.append("extra")
        return c
print(check_sequence("komal"))      # Reverse of sequence : lamok
print(check_sequence([11,22,33]))   # Reverse of sequence : [33, 22, 11]
print(check_sequence((1,2,3)))      # Reverse of sequence : (3, 2, 1)
print(check_sequence({12,13}))      # {'extra', 12, 13}
print(check_sequence({1:22,4:55}))  # {1: 22, 4: 55, 'key': 'Extra_value'}
'''

# 12.write a function to print the below output
# func("TRACXN",1)  #should print RCN
'''
s="TRACXN"
def func():
    for i in range(1,len(s),2):
        print(s[i],end="")  # RCN
func()
'''

# OR
# print()
'''
# s="TRACXN"
def func(a,b):
    return a[b::2]
print(func("TRACXN",1))   # RCN
'''


# 13.write a function to print the below output func("TRACXN",0)
#should print TAX
'''
def match(a,b):
    return a[b::2]
print(match("TRACXN",0))  # TAX
'''

# OR
'''
s= "TRACXN"
def match(s):
    for i in range(0,len(s),2):
        print(s[i],end="")     # TAX
match(s)
'''


# 14.A function take variable number of positional arguments
# as input. how to check if the arguments are more than 5.
'''
def cont_args(*args):
    if len(args)>5:
        print("Arguments are more than 5")
    else:
        print(args)
cont_args(1,2,3,4,4,5)  # Arguments are more than 5
cont_args(1,2)          # (1, 2)
'''


# 15.WAF to reverse any iterable without using reverse function
'''
iter=eval(input("Enter any iterable : "))
def rev():
    res = ""          # for string
    for i in iter:
        res=i+res
    return res
print(rev()) # enawanos
'''

# using slicing
'''
def reverse(iter):
    if isinstance(iter,(str,list,tuple,set,dict)):
        return iter[::-1]
print(reverse("komal"))         # lamok
print(reverse([1,2,3]))         # [3, 2, 1]
print(reverse((33,44,55)))      # (55, 44, 33)
print(reverse({'hi',"bye",90})) # TypeError: 'set' object is not subscriptable
'''


# 16.waf to return a dictionary with characters and ascii value pair

'''
chr=eval(input("Enter any character : "))
d={}
def dic_char():
    for i in chr:
        d[i]=ord(i)
    return d
print(dic_char())
# Enter any character : "programming"
# {'p': 112, 'r': 114, 'o': 111, 'g': 103, 'a': 97, 'm': 109, 'i': 105, 'n': 110}
'''


# 17.waf to reverse a iterable if you are passing
# string or list or tuple else print type of the data
'''
iter=eval(input("Enter any iterable : "))
def check_itr():
    if isinstance(iter,(str,list,tuple)):
        return iter[::-1]
    else:
        return iter,type(iter)
print(check_itr())
# Enter any iterable : [1,2,3] --->  [3, 2, 1]
# Enter any iterable : (11,22) ---> (22, 11)
# Enter any iterable : "komal" --->  lamok
'''

#  **************************  Variable scope   **************************
"""
--> Scope is a place where we specify the variable
--> There are 3 types of scope : 
    1 : local scope     --> The variable which is declare inside the function we called ite as local varibale
                        --> The scope of local variable is from beginning of the function till end of the function
                        --> we can access local variable only within the function we cant access outside the function
                        --> If we want to access local variable outside the function then we should use "return keyword"
    
    2 : global scope    --> Any variable which is created or declared outside the function or above the function declaration is called global variable
                        --> we can access global variable inside the function as well as outside the function
                        --> If we want to modify global variable inside the function then we need to declared that variable as global by using "global keyword"
    
    3 : nonlocal scope :--> Nonlocal variables are neither local nor global variable
                        --> nonlocal variable present in only nested functions
                        --> we can access non local variable inside the nested function but we want modify them
                        --> If we want to modify nonlocal variable then we need to declared it as nonlocal variable by using "nonlocal keyword" 
"""

# Example : Local variable
'''
def func():
    a=100
    print(a)  # 100
func()
print(a)  # NameError: name 'a' is not defined
'''


# 2 :
'''
def func(n1,n2):
    print(n1+n2)     # 30
func(10,20)
print(n1+n2)         # NameError: name 'n1' is not defined
'''

# 3 : using return
'''
def func(n1,n2):
    return n1+n2     # 30
print(func(10,20))
# print(n1+n2)
'''


# 2 : Example : Global variable
'''
n=10
def fun():
    print(n)   # 10
fun()
print(n)      # 10
'''

# Example modify global variable
'''
b=20
def func():
    b=b+10
    print(b)
func()   # UnboundLocalError: cannot access local variable 'b' where it is not associated with a value
'''

# modification in global variable
'''
c=30
def func():
    global c
    c=c+20
    print(c)   # 50
func()
print(c+10)    # 60
'''


# Example : nonlocal variable

# 1 :
'''
def nest():
    n=10     # nonlocal variable || local for nest || global for inner ||
    def inner():
        m=20
        print(m)   # 20
        print(n)   # 10
    inner()
nest()
'''

# modification in nonlocal variable
'''
def test1():
    n=10
    def spam():
        nonlocal n
        m=20
        print(m)   # 20
        n=n+1
        print(n)   # 11
    spam()
test1()
'''











