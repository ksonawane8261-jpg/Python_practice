#    REGULAR EXPRESSION

"""
---> If we want to represent group of string according to particular pattern or format we need to go for Regular Extoression
--->If we want to use regular expression -- then we need to import
    import re
---> The main application areas of regular expression are :
    1: To develop pattern matching applications
    2: To develop communication protocols like ip address,emails

--> Important function of RE
    1 : match()
    2 : full match()
    3 : search()
    4 : findall()
    5 : sub()
    6 : subn()
    7 : split()

"""
import re

"""
1 : match() : We can use match () to check the given pattern is at beginning of target string
    Syntax : 
            var_name=re.match("pattern",source_string)
--> : If match is available then we will get match object, otherwise we will get NONE
"""

# Example :

"""
import re
s="lets play with python"
x=re.match("lets",s)
print(x)
print(x.start())
print(x.end())
print(x.group())

y=re.match("with",s)
print(y)

"""


'''
2 : fullmatch() : we can use fullmatch() function to match a pattern to all of target string
                that is complete pattern string should be matched  according to given source string
            --> If complete string get matched then it will  returns match object, otherwise we get NONE
            Syntax : 
                    var_name=fullmatch("pattern",source_string)
                    
'''

# EXAMPLE :

'''
import re
s="Lets play with python"
x=re.fullmatch("Lets play with python",s)
print(x)

y=re.fullmatch("play with python",s)
print(y)
'''

"""
3 : search() : we can use search() function to search given pattern  in the given string
                If match is available then it returns match object which represent first occurance of the match
                If match is not available then we get NONE
        Syntax :
                var_name=re.search("pattern",source_string)
"""

# EXAMPLE :

"""
import re
s="lets play with python"
x=re.search("e",s)
print(x)

y=re.search("play",s)
print(y)
print(y.start())
print(y.end())
print(y.group())
"""

'''
4 : findall : we can use findall() to find all occrances of the match
                It returns list objects whitch contains all occrances
        syntax : 
                var_name=re.findall(pattern,source_string)
                
'''
#EXAMPLE :

'''
import re
s="Lets Play With Python"
x=re.findall('[A-Z]',s)
print(x)
x1=re.findall('[a-z]',s)
print(x1)


print(len(x),len(x1),len(x2))
'''


"""
5 : sub() : sub means substitution or replacement
            In the target string, every matched pattern will be replaced with provided replacement
            syntax: var_name=re.sub(pattern,relacement,source_string)

"""

# Example :

"""
import re
r="python programming language"
x=re.sub("p","*",r)
print(x)
x1=re.sub("m","#",r)
print(x1)
"""

'''
6 : subn() : subn() is exactly same as sub() except it can also return the numbers of replacement
             It returns a tuple where first element is result string and second element is number of replacement
    syntax :  var_name=re.subn(pattern, replacement,source_string)              
'''
# EXAMPLE :

"""
r="python programming language"
x=re.subn("p","*",r)
print(x)
"""

"""
7 : split() : If we want to split the given target strig according to particular pattern we should go for split()function
        syntax : var_name=re.split(pattern,source_string)
"""





















# ******************************* PROGRAMMING QUESTIONS *************************

# 1.WAP to find the length of the string without using inbuilt funct.
# s='hellopython









"""
# 1 : wap to check whether the first letter and last letter of given string is uppercase
s=eval(input("Enter any string : "))
if s[0].isupper() and s[-1].isupper():
    print("True")
else:
    print("False")

"""


'''
# 2 : wap to check given string is palindrome or not without using [::-1]
s=eval(input("Enter any string : "))
s1=''
for i in s:
    s1=i+s1
if s==s1:
    print("Its a palindrome")
else:
    print("Its not a palindrome")

'''

# 3 :
# n=eval(input("Enter how many even numbers you want : "))


'''
# 4 :
n=eval(input("enter any number: "))
n1=n%10
if n1%2==0:
    print("even")
else:
    print("not even")
'''

"""
#5 : wap to print reverse of that number

n=eval(input("Enter any number : "))
rev=0
while n>0:
    l=n%10
    rev=rev*10+l
    n=n//10
print(rev)

# or

n=eval(input("Enter any number : "))
rev=n
sum=0
l=len(str(n))
while n>0:
    t=n%10
    sum=sum+t**l
    n=n//10
if sum==rev:
        print("Yes its armstrong number")
else:
        print("No its not armstrong number")
"""

'''
# 7 :

l=eval(input("Enter list : "))
rev=[]
for i in l:
    if i not in rev:
        rev.append(i)
print(rev)

'''

"""
# s=eval(input("Enter any string : "))
# s1=''
def swap(s,s1=''):
    for i in s:
        if 'a'<=i<='z':
            s1=s1+chr(ord(i)-32)
        else:
            s1=s1+chr(ord(i)+32)
    return s1
print(swap('helloworld'))
print(swap('Hello PYTHON'))
"""

"""
l=[1,3,5,7,2,4,6,7,3,1]
l2=[]
for i in l:
    if i not in l2:
        l2.append(i)
print(l2)
"""
'''
s=('Life is full of surprises and miracles')
max_len=0
longest_word=''
x=s.split()
for i in x:
    if len(i)>max_len:
        max_len=len(i)
        longest_word=i
print(longest_word)
'''

"""
#30.WAP to get 1234
t=('1','2','3','4')
res=''
for i in t:
    res=res+i
print(res)
"""

'''
0#31.How to getelementsthatarepresentinlistbbutnotinl ist

a=['hello','hai','world']
b=['hello','hai','world','python']

# c=set(a)
# d=set(b)
# print(d.difference(c))

for i in b:
    if i not in a:
        print(i)

'''

"""
#32. a function takes variable number of positional arguments as input
# how to check if the arguments are more than 5

def check(*args,**kwargs):
    if len(args)>5:
        print(f'The argument are {len(args)} which is more than 5')
check(1,3,5,7,8,9)
check(11,22,33)
"""

'''
# 34.WAFtoreverseanyiterablewithoutusingreversefunction
def rev(iterable):
    s=''
    for i in iterable:
        s=i+s
    return s
print(rev("hello"))

# or

def rev(*args):
    for i in args:
        if isinstance(i,(str,list,tuple)):
            return i[::-1]
        return args
print(rev('hello'))
print(rev([1,2,3,4]))
print(rev((5,6,7,8)))

'''

"""
# waf to get the below output
# func('TRACXN',0)-->RCN
# func('TRACXN',1)-->TAX

def func(s,i):
    if i==0:
        print(s[1::2])
    else:
        print(s[0::2])
func('TRACXN',0)
func('TRACXN',1)

"""


'''
# 36.WAPtosumallthenumbersinbelowstring
# s='Sony12India567pvt21ltd'
##1+2+5+6+7+2+1=24

s='Sony12India567pvt21ltd'
sum=0
for i in s:
    if i.isdigit():
        sum=sum+int(i)
print(sum)

'''

dict1={'a':1 ,'b':2,d':4}
d={}
def merge_dict():
    for key1,value1 in dict1.items():
        for key2,value2 in dict2.items():
            print(d,end=" ")
            if dict1[key1]==dict2[key2]:
                d[key1]=d[value1]+d[value2]
            # else:
            #     d[i]=j
    print(d)
merge_dict(dict1,dict2)