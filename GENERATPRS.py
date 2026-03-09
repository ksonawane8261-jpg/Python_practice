#   generators

"""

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
"""


# 1 : wap to generate a+b,a-b,a*b,a/b by taking a and b from user

'''
def operations(a,b):
    yield a+b,a-b,a*b,a/b
# print(list(operations(20,4)))

x=operations(20,4)
print(next(x))

'''

"""
def operations(a,b):
    yield a+b,a-b,a*b,a/b
print(next(operations(44,87)))
"""

# 2 : wap to generate only values which are divisible by 5

"""
l=[34,55,60,56,78,90,25,40]
def divisible_num(l):
    for i in l:
        if i%5==0:
            yield i
# print(list(divisible_num([34,55,60,56,78,90,25,40])))

x=divisible_num([34,55,60,56,78,90,25,40])
print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))

"""


# 3 : wap to return a iterator which is having square root of values present in the list

'''
import math
l=[25,36,49,81,9,16]
def square_root(l):
    for i in l:
        # if i==math.sqrt(i):
        # if i==i*0.5:
            yield i
print(list(square_root([25,36,49,81,9,16])))

'''

# 4 : wap to return a iterator having tuples of word and its len pair and typecast into dictionary

"""

l=["instagram","facebook","whatsapp","meta","oracle"]
def func(l):
    for i in l:
        t=(i,len(i))
        yield t
# print(dict(func(["instagram","facebook","whatsapp","meta","oracle"])))

x=func(["instagram","facebook","whatsapp","meta","oracle"])
print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))

"""


# 5 : wap to generate only numeric values in given list

'''
l=["flipkart","Amazon",78,[2,3,4],78,9.87,(5,3),45.36]
def num(l):
    for i in l:
        if isinstance(i,(int,float,complex,bool)):
            yield i
print(list(num(["flipkart","Amazon",78,[2,3,4],78,9.87,(5,3),45.36])))

x=num(["flipkart","Amazon",78,[2,3,4],78,9.87,(5,3),45.36])
print(next(x))
print(next(x))
print(next(x))
print(next(x))

'''

"""
l=["flipkart","Amazon",78,[2,3,4],78,9.87,(5,3),45.36]
def num(l):
    for i in l:
        if isinstance(i,(int,float,complex,bool)):
            yield i
print(list(num(["flipkart","Amazon",78,[2,3,4],78,9.87,(5,3),45.36])))
# print(next(x))

"""


# 6 : wap to generate a list if it is individual data type reverse it else return as it is

"""
l=["flipkart","Amazon",78,[2,3,4],78,9.87,(5,3),45.36]               # ERROR
def individual_dt(l):
    for i in reversed(l):
        if isinstance(i,(int,float,complex,bool)):
            # x=reversed(i)
            yield i
        else:
            yield i
print(list(individual_dt(["flipkart","Amazon",78,[2,3,4],78,9.87,(5,3),45.36])))
"""

"""
l=["flipkart","Amazon",78,[2,3,4],78,9.87,(5,3),45.36]
def indivisual(l):
    for i in l:
        if isinstance(i,(int,float,complex,bool)):
            a=i[::-1]
            yield a
        else:
            yield i
    # print(l)
print(list(indivisual(["flipkart","Amazon",78,[2,3,4],78,9.87,(5,3),45.36])))
"""


# 7 : wap to generate only the string with odd length in given list

'''
l=["alexa","siri","google","cortrena"]
def odd_len(l):
    for i in l:
        if len(i)%2==1:
            yield i
print(list(odd_len(["alexa","siri","google","cortrena"])))

'''



# 8 : wap to create a list of numbers if number are even square it else cube it

"""
l=[2,3,4,5,6,7]
def sq(l):
    for i in l:
        if i%2==0:
            yield i**2
        else:
            yield i**3
print(list(sq([2,3,4,5,6,7])))

# x=sq(next([2,3,4,5,6,7]))
# print(x)
"""



# 9 : wap to return a list if words is of even length reverse it

"""
l=["hello","world","python","apple","google","walmart"]
def even_len(l):
    l1=[]
    for i in l:
        if len(i)%2==0:
            l1.append(i)
    yield l1
print(list(even_len(["hello","world","python","apple","google","walmart"])))

"""


# 11 : wap to generate the first letter of the word as key and words starting with letter as value           # ERRor
# s="python is a programming language and programming is part of life"

# output:-->[{'p': ['python', 'programming', 'programming', 'part'], 'i': ['is', 'is'], 'a': ['a', 'and'], 'l': ['language', 'life'], 'o': ['of']}]

"""
s="python is a programming language and programming is part of life"

def check(s):
    d={}
    for i in s.split():
        if i[0] not in d:
            d[i[0]]=[i]

        else:
            d[i[0]]+=[i]

    yield d

print(list(check(s)))

"""












# 12 : wap to generate a list if it is individual data type
#reverse it else keep it as it is

"""
a=["good",45,[1,2],78.6,(4,5),8+7j,{9,7},False,{"a":75}]
def individual_dt(a):
    l=[]
    for i in a:
        if isinstance(i,(int,float,complex,bool)):
            # l.append(a[i][::-1])
            l.append(reverse())
        else:
            l.append(i)
    yield l
print(list(individual_dt(["good",45,[1,2],78.6,(4,5),8+7j,{9,7},False,{"a":75}])))
"""


# 1 : wap to generate only the string with odd length

"""
words=["king","queen","jack","kohli","hero"]
l=[]
def ops(words):
    for i in words:
        if len(i)%2==0:
            l.append(i)
    print(l)
ops(["king","queen","jack","kohli","hero"])
"""


#2 : wap to generate only numeric values in list

"""

items=["hello",23,85.6,[4,2,9],True,3+5j]
l1=[]
def num(items):
    for i in items:
        if isinstance(i,(int,float,bool,complex)):
            l1.append(i)
    yield l1
print(list(num(["hello",23,85.6,[4,2,9],True,3+5j])))

"""

