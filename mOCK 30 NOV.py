# 1 :
"""
a=50
b=0

try:
    print(a/b)
except NameError:
    print("nameerror handled")
except AttributeError:
    print("attribute error handle")
except ZeroDivisionError:
    print("Zero division error handled")

"""
from itertools import count

# 2 :
"""
s="python"

try:
    print(int(s))
except ValueError:
    print("value error handled")

"""


# 3 :
"""
d={1:"hii",2:"python",3:"programming",4:"batch"}

try:
    print(d[6])
except (NameError,ValueError,AttributeError,TypeError,KeyError,IndexError):
    print("keyerror handled")

"""

# 4:

"""
l=[11,22,33,44,55]

try:
    print(l[6])
except IndexError:
    print("error handled")

"""


# 5 :

"""
l=[1,2,3,4,5]
def add(l):
    cnt=0
    for i in l:
        cnt=cnt+i
    print(cnt)
add([1,2,3,4,5])

"""


# 6 :

"""
s="python programming"
x=s.split()
def check(x):
    n=eval(input("Enter any character : "))
    if n in x:
        print("its a substring")
    else:
        print("Its not a substring")
check("python programming")

"""


# 7:

"""
a="THINK AND ANSWER"
x=a.split()
def lower(x):
    print(x.lower())
lower("THINK AND ANSWER")

"""


# 8 :

"""
a=45
b=76

a=a+b
b=a-b
a=a-b

print(f' after swapping : {a=} and {b=}')

"""


# 9 :

"""
s="Sony12INDIA567pvt211d"
sm=0
for i in s:
    if i.isdigit():
        sm=sm+int(i)
print(sm)

"""

# 10 :

"""
s="helloworld"
d={}
for i in s:
    if s.count(i)>1:
        d[i]=s.count(i)
print(d)
"""




# global and non local variable example

"""
a=100
def fuct1():
    global a
    a=a+500
    print(a)
fuct1()
print(a)



x=300
def func():
    y=400
    def func2():
        nonlocal y
        y=y+100
        print(y)
    func2()
func()
"""

# return :

# return keyword will stop the execution
# return keyword cannot return to function block
# we cant use multiple return keyword

# yield :

# yield keyword will pause or hold the execution
# return keyword will return to function block
# we can use multiple yield keywords
# For memory saving purpose we use yield keyword