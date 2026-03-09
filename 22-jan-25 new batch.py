"""
i=ord('A')
while i<=ord('Z'):
    print(chr(i),end=" ")
    i=i+1

print()

i=ord('a')
while i<=ord('z'):
    print(chr(i),end=" ")
    i=i+1

print()

i=ord('A')
j=ord('a')
while i<=ord('Z') and j<=ord('z'):
    print(chr(i),chr(j),end=" ")
    # print(chr(j),end)
    i=i+1
    j=j+1

"""
from itertools import count
from subprocess import check_output

print()

"""
even=[]
odd=[]
i=0
while i<=20:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
    i+=1
print(even)
print(odd)

"""

"""
# 1 : 20 natrual numbers

i=1
while i<=20:
    print(i,end=" ")
    i=i+1

print()
"""

#5: wap to print series of even numbers till 20 in reverse order
"""
i=20
while i>=1:
    print(i,end=" ")
    i=i-1

print()
"""

"""
# 6: wap to count numbers of occurrence of specified elements in the collection

s='Hello guys Good morning python is a programming language'
c= eval(input("Enter any char: "))
cnt=0
i=0
while i<=len(s):
    if c==s[i]:
     cnt=cnt+1
     print(s[i])
     i=i+1
print(c,cnt)

"""

"""

# 7 :wap to print even positional characters in the given string
# s="hello world"
#output:-->h l o w r d

s="hello world"
i=0
while i<=len(s):
    print(s[i],end=" ")
    i=i+2
"""

"""

# 8 : wap to display the position of the substring
# s="hello world"

st="hello world"
s=eval(input("Enter any string : "))
i=0
c=0
while i<=len(st)-1:
    if s==st[i]:
        print(i)
    i=i+1

"""

"""


# 9:wap to print the number Table by using data given by user (take user input)
# #expected output:-->2*1=2  2*2=4............2*10=20

t=eval(input("Enter  number: "))
i=1
while i<=10:
    print(f"{t} * {i} = {t*i}")
    i=i+1
"""

"""
#10.wap to print the names only if the length of the names is even
l=["vaidegi","ashwini","patil","srinidhi","susmitha","rahul","priyanka","usha"]
i=0
while i<=len(l)-1:
    if len(l[i])%2==0:
        print(l[i],end=" ")
    i=i+1

"""



"""
# 11.wap to print the elements which in tuple, print only the if it is collection data types

values=(10,2.5,[10,20],"hero", True,(3,4,5),{2,7},{90:"super"})
# print(len(values))
i=0
while i<=len(values)-1:
    if isinstance(values[i],(str,list,tuple,set,dict)):
        print(values[i],end=" ")
    i=i+1
"""


"""
#12.wap to print the name which is starting with vowel in the given list

names=["agra","bangalore","mumbai","pune","indore","isha","eshwar","surat"]
print(len(names))
i=0
while i<=len(names)-1:
    if names[i][0] in 'aeiou':
        print(names[i],end=" ")
        i=i+1

"""

"""
#13.wap to print sum of numbers in the list

l=[2,4,6,7,8,9]
sm=0
i=0
while i<=len(l)-1:
    sm=sm+l[i]
    i=i+1
print(sm)
"""


"""

#14.wap to extract only vowels and digits from the given string

s="hellopython123"
print(len(s))
i=0
while i<len(s):
    if s[i] in "aeiou" or s[i].isdigit():
        print(s[i],end=" ")
    i=i+1

"""

"""
#15.wap to iterate inside the list check if it is having nested list if yes merge it
# list1=["hello",10,20.55,True,False,"hai","bye",[False,"goodnight","enjoy the holiday"]]
#excepted output:-->list1=["hello",10,20.55,True,False,"hai","bye",False,"goodnight","enjoy the holiday"]

list1=["hello",10,20.55,True,False,"hai","bye",[False,"goodnight","enjoy the holiday"]]
i=0
while i<len(list1):
    if isinstance(list1[i],list):
        x=list1.pop()
        print(x)

        y=list1+x
        print(y)
    i=i+1
"""




"""
# 16.wap 
if a names ends with vowels then reverse a names else print its length

names=["Kumar","Lakita","Umesh a","Priyanka"]
i=0
while i<len(names):
    if names[i][-1] in 'aeiouAEIOU':
        print(names[i][::-1],end=" ")
    else:
        print(len(names[i]))
    i=i+1
"""

"""

# 17.wap to print all individual data type from list

data=[34,"hai",3+4j,(1,2),{3,4},False,3.4]
i=0
while i<len(data):
    if isinstance(data[i],(int,float,complex,bool)):
        print(data[i],end=" ")
    i=i+1

"""

"""
# 18.wap to print each characters from a string

s="python masters"
i=0
while i<len(s):
    print(s[i],end=" ")
    i=i+1
"""



















# 25 jan 2025 -----> FUNCTION TOPIC






# 1 : wap to return dic with char and ascii value pair
"""

s=eval(input("Enter any string : "))

def func(s):
    d={}
    for i in s:
        d[i]=ord(i)
    print(d)
func(s)

"""


# 2 : wap to perform addition and subtraction if "a" is greater thab "b" return sum else return differnce

"""
a=eval(input("Enter first number : "))
b=eval(input("Enter second number : "))

def func():
    if a > b:
        return a+b
    else:
        return a-b
print(func())

"""



# 3 .wap to return len of variable keyword argument


# 5. wap to search for char in given string and add return corresponding index

"""
s="coding part is done"
def func(s):
    s1 = eval(input("enter any substring : "))
    for i in range(len(s)):
        if s[i]==s1:
            print(i)
func(s)
"""



# 6. wap to squaring of elemnet in the given list

"""
l=[1,2,3,4,5]
l1=[]
def sqr(l):
    for i in l:
        l1.append(i**2,end=" )
sqr([1,2,3,4,5])

"""

# 7. wap to fetch last digit number

"""
n=eval(input("Enter any number : "))
def func():

    return n%10

print(func())

"""


# 8. wap to read 3 nos from users first to  numbers  by should be added and the result of addition should be substracted by their number

"""
n1=eval(input("Enter first number : "))
n2=eval(input("Enter second number : "))
n3=eval(input("Enter third number : "))
def mat():
    add=n1+n2
    print(add)
    sub=n3-add
    print(sub)
mat()

"""

# 9 : wap to find square,cub, square root and cube root of numb
"""
import math
n=eval(input("Enter any number : "))
def func():
    print(n**2)
    print(n**3)
    print(math.sqrt(n))
    print(math.cbrt(n))
func()
"""


# 10. wap to check given char is alphabet or digit or spl chat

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






























# 1. wap to reverse a list

"""

s=['hello','hai','python']
print(list(reversed(s)))

print()

s=['hello','hai','python']
res=[]
for i in s:
    # print(i,end=" ")
    res=[i]+res
print(res)

"""

# 2.

"""
s='hellohai'
for i in s:
    if s.count(i)>1:
        s=s.replace(i,"-")
print(s)

"""


# 3.

"""

s='Life is full of surprises and miracles'
x=s.split()
# print(x)
longest=0
for i in x:
        if len(i)>longest:
            longest=len(i)
print(longest)

"""


# 4.

"""
s="Morning vibes"
# print(len(s))


cnt=0
for i in range(len(s)):
    cnt=cnt+1
print(cnt)

"""

"""

# using function 

s="Morning vibes"
print(len(s))

def length():
    cnt=0
    for i in s:
        cnt=cnt+1
    print(cnt)
length()

"""


# 5.

"""
s="SonyIndia567pvt21td"
sm=0
for i in s:
    if i.isdigit():
        # print(i,end=" ")
        sm=sm+int(i)
print(sm)
"""


# 6.
"""
s=[1,3,5,7,9,10]
l=[]
for i in range(1,11):
    if i not in s:
        l.append(i)
print(l)

"""
























# EXCEPTION HANDLING



# default except block

"""
a=[1,2,3,4,5]
try:
    print(a[100])

except :
    print("Error handling")
    
"""

# 2. specific except block

"""
a=[1,2,3,4,5]
try:
    print(a.upper())
    
except AttributeError:
    print("Attribute error is handled")
"""


# 3. multiple except block

"""
a=[1,2,3,4,5]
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
# or

"""
s="good morning"
try:
    print(s.append("hii"))

except (NameError,SyntaxError,KeyError,ZeroDivisionError,AttributeError,IndentationError):
    print("Error is handled")

"""



# 4. generic except block

"""
a=10
b=5


try:
    print(a/c)

except Exception as msg:
    print("error is handled")
    print(msg)
"""

# 5. Finally block

"""
a=10
b=5

try:
    print(a/c)

except Exception as msg:
    print("error is handled")
    print(msg)
finally:
    print("End of the code")
"""


# user defined error

"""
class LeapYearError(Exception):
    pass

n=eval(input("Enter any year : "))
if n%4==0:
    print("Its a leap year")
else:
    raise LeapYearError()

"""


# combination of try,except,else and finally block

"""
a=[11,22,33,44]
try:
    # print(a[2])
    print(a[10])
except:
    print("Error is handled")
else:
    print("no error")
finally:
    print("always executed")

"""


# nested try and except block

"""
s="morning vibes"

try:
    print(s.upper())

    try:
        print(s[20])

    except:
        print("error in inner block")

except:
    print("error in outer block")


"""