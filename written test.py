# 1: wap to find length of the string without using inbuilt function
"""
s="hello python"
n=0
for i in s:
    n=n+1
print(n)

"""


# 2 : wap to replace one string with anather

"""
s="hello world"
x=s.split()
for i in x:
    s=s.replace("world","universe")
print(s)

"""


# 3 : w a function convert uppercase into lowercase and vice varsa

'''
def lu():
    a=eval(input("Enter any string : "))
    if a.upper():
        print(a.lower())
    else:
        print(a.upper())
lu()
'''

"""
def f1():
    a=eval(input("Enter any string : "))
    x=a.swapcase()
    return  x
print(f1())

"""



# 4 : wap to swap 2 numbers without using third variable

"""
a=45
b=76
def swap(a,b):
    c=b
    b=a
    a=c
    print(a)
    print(b)
swap(45,76)

a=45
b=76
a=a+b
b=a-b
a=a-b
print(a,b)

"""


# 5 : write a function whitch takes list of string and int,float if it is of string print itas it is else reverse it

"""
l=[34,"hello","apple",56.7,4545,67.8,"google",45]
l1=[]
def fuct(l):
    for i in l:
        if isinstance(i,str):
            l1.append(i)
        else:                      # else part not working
            l1.append((str(i)[::-1]))
    print(l1)
fuct([34,"hello","apple",56.7,4545,67.8,"google",45])

"""



# 6 : wap to find longest word in sentence

'''
s="Life is full of surprises and miracles"
x=s.split()
longest=0
for i in x:
    if len(i)>longest:
        longest=len(i)
        str1=i
print(str1)
'''


# 7 : how to get elements that are present in a list b but not in list a         # output blank space

'''

a=["hello","hai","world","bye"]
b=["hello","hai","world","goo"]
for i in zip(a,b):
    if i in a and i not in b:
        print(i,end=" ")

'''

"""

a=["hello","hai","world"]
b=["hello","hai","world"]
x=set(a)
y=set(b)
print(x.difference(y))

# OR

a=["hello","hai","world","bye"]
b=["hello","hai","world","gooo"]
x=set(a)
y=set(b)
print(x.difference(y))

"""

# 8: wap to print repeated  char and count the same

"""
s="helloworld"
d={}
for i in s:
    if s.count(i)>1:
        # if i not in d:
        d[i]=s.count(i)
print(d)

"""

#9 : wap to find the duplicates elements in the list without using inbuilt function\\

"""
s=["apple","google","gmail","apple","yahoo","google"]
for i in s:
    if s.count(i)>1:
        print(i,end=" ")
"""


# 10 : how to create a tuple of numbers from 0-10 using range function
'''
t=[]
for i in range(0,11,1):
    if i not in t:
        t.append(i)
print(tuple(t))

'''



# 11 : write a method that returns last digit of an integer using function

"""
def func():
    n=eval(input("Enter any number : "))
    return n%10
print(func())

"""


# 12 : wap to find the count of the white spaces

'''
s="hai hello how are you"
for i in s:
    if i==" ":
        a=s.count(i)
print(a)

'''



# 13 : wap to print only non repeated characters in a string

"""
s="hai hello how are you"
s1=" "
for i in s:
    if s.count(i)<=1:
        print(i,end=" ")

"""



# 14 : wap to check if the year is leap year or not

"""
y=eval(input("Enter any year : "))
if y%4==0:
    print("its a leap year")
else:
    print("Its not a leap year")

"""



# 15 : wap to print prime numbers from 1 to 50

"""
for i in range(1,51,1):
    print(i,end=" ")

"""

# 3: wap to convert "hello welcome to python" to comma seperater string

'''
s="hello welcome to python"
x=s.split()
for i in x:
    print(i,end=",")
'''



# 3: wap to get below output

'''
s="Hi How are you"
x=s.split()
rev=" "
for i in x:
    rev = i + rev
print(rev,end=" ")

'''


# 4 : wap to reverse the values in the dictionary if value is of string type

"""
s={"a":"apple","one":1,"b":"ball","three":3,"four":4,"n":45.7}
d={}
for i in s.values():
    if isinstance(i,str):
        d[i[0]]=i[::-1]
print(d)
    # print(i,end=" ")
"""

