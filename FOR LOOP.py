# for loop

# wap to print all characters in the given collection data type

# # string data type
#
# s="programming"
# for i in s:
#     print(i,end=" ")

# print()

# # list data type
# l=["hii",3,5,6,1]
# for i in l:
#     print(i,end=" ")

# print()

# #tuple data type

# t=("l",3,8,6,4,"good")
# for i in t:
#     print(i,end=" ")

# print()
#
# # set data type

# st={1,2,3,4,7}
# for i in st:
#     print(i,end=" ")

# print()

# # dict data type
#
# d={1:2, 4:5, 7:8}
# for i in d:
#     print(i,end=" ")

# print()

# d={1:2, 4:5, 7:8}
# for i in d.values():
#     print(i,end=" ")

# print()
# d={1:2, 4:5, 7:8}
# for i in d.items():
#     print(i,end=" ")

# print()

# even=[]
# odd=[]
# for i in range(0,21,1):
#     if i%2==0:
#         even.append(i)
#     else:odd.append(i)
# print(even)
# print(odd)

# wap to print only collection data types

# s=[1,3.4,"True",True,"False",[1,2,3],{56},{90:12}]

# for i in s:
#     if isinstance(i,(str,tuple,list,dict,set)):
#         print(i,end=" ")

# print()
# # # for individual

# for i in s:
#     if isinstance(i,(int,float,complex,bool)):
#         print(i, end=" ")


# wap to find in the given string how many uppercase lowercase digits and spaces
# u=[]
# l=[]
# d=[]
# s=[]
# x="good evening INDIA welCOME TO deCCan2024"
# for i in x:
#     if i.isupper():
#         u.append(i)
#     elif i.islower():
#         l.append(i)
#     elif i.isdigit():
#         d.append(i)
#     else:
#         s.append(i)
# print(u)
# print(l)
# print(d)
# print(s)


# x="good evening INDIA welCOME TO deCCan2024"
# cnt_upper=0
# cnt_lower=0
# cnt_digit=0
# cnt_space=0
# for i in x:
#     if i.isupper():
#         cnt_upper=cnt_upper+1
#     elif i.islower():
#         cnt_lower=cnt_lower+1
#     elif i.isdigit():
#         cnt_digit=cnt_digit+1
#     else:
#         cnt_space=cnt_space+1
# print(cnt_upper)
# print(cnt_lower)
# print(cnt_digit)
# print(cnt_space)


# wap to print characters and ascii value in dictionary format
#s="programming"        # ooutput : {p : ascii value, r: asci value, .......}

# s="programming"
# i=0
# d={}
# for i in s:
#     print(s[i],ord(i))
#     i=i+1

# wap to print cstring character as a key and therr ascii value as a values
# s="programming"
# d={}
# for i in s:
#     print({i : ord(i)})

    # or
# s="programmimg"
# d={}
# for i in s:
#     d[i]=ord(i)
# print(d)

# s="programming"
# d={}
# for i in s:
#     d.update({i:ord(i)})
# print(d)






# s="evening"
# for i in range(0,len(s),1):
#     print(i,s[i])





#               # enumerate
"""
enumerate is a built-in class whitch is used to print both position as well as element
it will give output in tuple form
syntax : ---> enumerate(itrable)     :----> it will give object address
To avoid of getting a
object address we have to do TYPECASTING or  LOOPING

# """
from doctest import DocTestRunner
from itertools import count
from math import factorial, floor
from os.path import split
from unittest.mock import right

# s="evening"
# print(enumerate(s))         # output : object address : 0x000001C508088220>

# To avoid 0x000001C508088220> this output we have to   typecasting or looping

# 1. TYPECASTING
"""
s="evening"
print(list(enumerate(s)))    # output : in tuple form

print(tuple(enumerate(s)))

"""

# LOOPING

"""
s="evening"
for i in enumerate(s):
    print(i)

# for list data type
"""
"""
l=[11,12,13]
print(list(enumerate(l)))

print(tuple(enumerate(l)))

print(set(enumerate(l)))

"""

# looping

'''
l=[11,12,13]
for i in enumerate(l):
    print(i)

'''
"""
reversed 

reversed is also a built-in class object 
reversed support / working for all itrables but revers() method only used in list data type
syntax :     reversed(itrable)

"""

'''
c="sql"
print(reversed(c))

# TYPECASTING

c="sql"
print(list(reversed(c)))

print(tuple(reversed(c)))

print(set(reversed(c)))

'''

# LOOPING
"""
c="sql"
for i in reversed(c):
    print(i)

print()

x=["walmart","super","virat","rohit",89]
for i in reversed(x):
    print(i,end=" ")

"""

# TYPECASTING
'''
x=["walmart","super","virat","rohit",89]
print(list(reversed(x)))
print(tuple(reversed(x)))
print(set(reversed(x)))
'''



"""
zip : 
If we want to match position to position then we use zip
It is also a built-in class object
It supports all itrables but length should be matched 
otherwise data loss happens if length not matched its a drawback of zip
syntax:    zip(itrable1, itrable2,..............,n)

"""

'''
s="python"
b=[1,2,3,4,5]
print(list(zip(s,b)))        # b getting loss

for i in zip(s,b):
    print(i)
'''


"""
zip_longest : 

to overcome the drawback of zip we use zip_longet
It is also a built-in class object
we have to import first : from itertools import zip_longest
It will give None value for unmatched elements

syntax : from itertools import zip_longest
          zip_longest(itrable1,itrable2,fill_value)

"""


# zip_longest

"""
from itertools import zip_longest

a=[1,2,3,4,5,6]
b=[11,12]

print(list(zip_longest(a,b)))


print(list(zip_longest(a,b,fillvalue=100)))
print(list(zip_longest(a,b,fillvalue=(100,200))))

"""

#FOR LOOP  level one questions

# 1.wap to print the number form 1 -20 segregate even and odd number into list
'''
even=[]
odd=[]
for i  in range(1,21,1):
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print(even)
print(odd)
'''

# 2
# .wap to extract vowels and digits in a string s="hello123"
'''
s="hello123"
for i in s:
    if i in "AEIOUaeiou" or i in "0123456789":   # i.isdigit()
        print(i,end=" ")
'''
'''
# 3.wap to capitalize only the first letter of every word in the given list

l=["vaidegi","rahul","shivam","kapil","patil"]
for i in l:
    print(i)
    print(i.capitalize())
'''

# 4.wap to extract only individual data types form the list
'''
l=["hello",1,23.4,5+6j,"guys",[2,3,4],True,False]
for i in l:
    if isinstance(i,(int,float,complex,bool)):
        print(i,end=" ")
'''


# 5.wap to extract only individual data types from the list and sum all the individual data types      # not done
'''
l=["hello",1,23.4,5+6j,"guys",[2,3,4],True,False]
sm=0
for i in l:
    if isinstance(i,(int,float,complex,bool)):
        sm=sm+i
        print(f"all individual types are : {i}")     # print(i)
print(sm)

'''

# 6.wap to print the count of alphabets and numbers and space in the given string
'''
s="india got the independence in the year 1947"
cnt_alpha=0
cnt_digit=0
cnt_space=0
for i in s:
    if i.isalpha():
        cnt_alpha=cnt_alpha+1
    elif i.isdigit():
        cnt_digit=cnt_digit+1
    else:
        cnt_space=cnt_space+1
print(cnt_alpha)
print(cnt_digit)
print(cnt_space)
'''


# 8.wap to create a dictionary and print the characters  and its Ascii value pair
# s="hello world output:--> {"h":ascii value,"e":ascii value........}

'''
s="hello world"
d={}
for i in s:
    d.update({i:ord(i)})
print(d)

'''

# 7.wap to check how many words are present in the given sentence # error
'''
s="hello world sentence"
x=s.split()
print(x)
cnt=0
for i in x:
    cnt=cnt+1
print(f"the total count of words in {s} are : {cnt}"
'''
'''
s="hello world sentence"
x=s.split()
print(x)
cnt=0
for i in s:
    cnt=cnt+1
print(cnt)
'''


# 9.wap to create a dictionary and traverse into it and if the length is even print as
# it else reverse it
# names=["apple","google","yahoo","microsoft","gmail","walmart"] #output:-->{'apple': 'elppa', 'google': 'google', 'yahoo': 'oohay', 'microsoft': 'tfosorcim', 'gmail': 'liamg', 'walmart': 'tramlaw'}
'''
names=["apple","google","yahoo","microsoft","gmail","walmart"]
d={}
for i in names:
    if len(i)%2==0:
        d[i]=i
    else:
        d[i]=i[::-1]
print(d)
'''

# 10.wap to print series of factorial(take user input)

'''
n=eval(input("enter any number : "))
fact=1
for i in range(1,n+1,1):
    fact=fact*i
print(fact)
'''

# 11.wap to create a dictionary with element and its count pair

# l=["yellow","red","black","pink","orange","green","red","pink","yellow"]
# output:-->{'yellow': 2, 'red': 2, 'black': 1, 'pink': 2, 'orange': 1, 'green': 1}

'''
l=["yellow","red","black","pink","orange","green","red","pink","yellow"]
d={}
for i in l:
    d[i]=l.count(i)
print(d)
'''



# 12.wap to find the length of the string without using inbuilt function

'''
s="Never Give Up"
print(len(s))
cnt=0
for i in s:
    cnt=cnt+1
print(cnt)
'''

# 13.wap to reverse a string without using inbuilt function
'''
x="you did it guys"
str1=""
for i in x:
    str1=i+str1
print(str1)

for i in reversed(x):
    print(i,end=" ")
'''


# 14.wap to print alternative character from a given string
'''
s="hello python"
for i in range(0,len(s)-1,2):
    print(s[i,],end=" ")

'''

# 15.
# 15.wap to create a dictionary index and word pair
# s="tomorrow is weekend and non-veg special"
# o/p:-->{0: 'tomorrow', 1: 'is', 2: 'weekend', 3: 'and', 4: 'non-veg', 5: 'special'}

'''
s="tomorrow is weekend and non-veg special"
d={}
x=s.split()
for i in range(0,len(x)):
    d[i]=x[i]                                               #print(i,x[i])
print(d)
    # OR
'''

# 16.wap to create a dictionary words and its length pair
# s="tomorrow is weekend and non-veg special"
# o/p:-->{'tomorrow': 8, 'is': 2, 'weekend': 7, 'and': 3, 'non-veg': 7, 'special': 7}

# s = "tomorrow is weekend and non-veg special"


# 17.wap to create a dictionary characters and its corresponding upper case characters
# s="sunday"
#  o/p:-->{'s': 'S', 'u': 'U', 'n': 'N', 'd': 'D', 'a': 'A', 'y': 'Y'}




# 18.wap to create a dictionary Ascii and character pair
# l=[89,51,111,77,108,120]
# o/p:-->{89: 'Y', 51: '3', 111: 'o', 77: 'M', 108: 'l', 120: 'x'}

# 19.wap to  create a list of characters and its Ascii value pair
# s="sunay"



# o/p:-->[('s', 115), ('u', 117), ('n', 110), ('d', 100), ('a', 97), ('y', 121)]


# 20.WAp to perform clear() in list without using inbuilt method
'''
s=[1,2,3,4,5,7]
for i in range(0,len(s)):
    del s[0]
print(s)
'''


# 21.wap to create a dictionary with words and its length pair and ends with vowel
'''
s="Today is Tuesday and attending python session"
d={}
x=s.split()
for i in x:
    if i[-1] in "aeiou":
        d.update({i:len(i)})
print(d)

# witout update method

k={}
x1=s.split()
for i in x1:
    if j[-1] in "aeiou":
        d[j][-1]
'''


# 22.wap to create a dictionary with letter and its words starting with that letter pair

# s="hi hello good morning welcome to python session"
#
#
# o/p:-->{'h': ['hi', 'hello'], 'g': ['good'], 'm': ['morning'], 'w': ['welcome'], 't': ['to'], 'p': ['python'], 's': ['session']}
#
#
#
#
# 23.wap to create a dictionary of characters and its indices pair
# s="hello python"
#
#
# o/p:-->{"h":[0,9],"e":1..........}
#
#
# 24.wap to create a dictionary word and reverse word pair
# s="tomorrow is weekend and non-veg special"
#
#
# o/p:-->{'tomorrow': 'worromot', 'is': 'si', 'weekend': 'dnekeew', 'and': 'dna', 'non-veg': 'gev-non', 'special': 'laiceps'}
#
#
# 25.Reverse a list without using any built-in functions and slicing.

#   l = [1, 2, 3, 4]




#      ####    FOR LOOP LEVEL 1 PROGRAMS      ###

# 1.wap to print the number form 1 -20 segregate even and odd number into list
'''
even=[]
odd=[]
for i in range(0,21,1):
  if i%2==0:
    even.append(i)
  else:
    odd.append(i)
print(even)
print(odd)
'''

# 2.wap to extract vowels and digits in a string s="hello123"
'''
s="hello123"
for i in s:
  if i in "aeiou" or i.isdigit():
    print(i,end=" ")
'''


# 3.wap to capitalize only the first letter of every word in the given list
'''
l=["vaidegi","rahul","shivam","kapil","patil"]
for i in l:
    print(i.capitalize(),end=" ")
'''

# 4.wap to extract only individual data types form the list
'''
l=["hello",1,23.4,5+6j,"guys",[2,3,4],True,False]
for i in l :
  if isinstance(i,(int,float,complex,bool)):
    print(i,end=" ")
'''


# 5.wap to extract only individual data types from the list and sum all the individual data types
'''
l=["hello",1,23.4,5+6j,"guys",[2,3,4],True,False]
sm=0
for i in l:
  if isinstance(i,(int,float,complex,bool)):
    print(i)
    sm=sm+i
print(f"sum of all individual data type is : {sm}")
'''


# 6.wap to print the count of alphabets and numbers and space in the given string
'''
s="india got the independence in the year 1947"
cnt_alpha=0
cnt_digit=0
cnt_space=0
for i in s:
  if s.isalpha():
    cnt_alpha=cnt_alpha+1
  elif s.isdigit():
    cnt_digit=cnt_digit+1
  else:
    cnt_space=cnt_space+1
print(f"count of alphabets :{cnt_alpha}")
print(f"count of digits : {cnt_digit}")
print(f"count of spaces : {cnt_space}")
'''

'''
s="india got the independence in the year 1947"
cnt_alpha=0
cnt_digit=0
cnt_space=0
for i in s:
    if i.isalpha():
        cnt_alpha=cnt_alpha+1
    elif i.isdigit():
        cnt_digit=cnt_digit+1
    else:
        cnt_space=cnt_space+1
print(cnt_alpha)
print(cnt_digit)
print(cnt_space)

'''
# 7.wap to check how many words are present in the given sentence

'''
s="hello world sentence"
x=s.split()
cnt=0
for i in x:
    cnt=cnt+1
print(f"the count of words present in given string : {cnt}")
'''

# 8.wap to create a dictionary and print the characters and its Ascii value pair
# s="hello world"
# output:--> {"h":ascii value,"e":ascii value........}

'''
s="hello world"
d={}
for i in s:
  print(i,end=" ")
'''

#wap to print how many characters present in the above string
'''
s="hello world"
ttl=0
for i in s:
  ttl=ttl+1
print(ttl)
'''

# 9.wap to create a dictionary and traverse into it and if the length is even print as it else reverse it
# names=["apple","google","yahoo","microsoft","gmail","walmart"]
# output:-->{'apple': 'elppa', 'google': 'google', 'yahoo': 'oohay', 'microsoft': 'tfosorcim', 'gmail': 'liamg', 'walmart': 'tramlaw'}

'''
names=["apple","google","yahoo","microsoft","gmail","walmart"]
d={}
for i in names:
  if len(i)%2==0:
    d[i]=i         # key-value pair syntax
  else:
    d[i]=i[::-1]   # key-value pair syntax
print(d)
'''

# 10.wap to print series of factorial(take user input)

'''
n=eval(input("enter number : "))
fact=1
for i in range(1,n+1,1):
  fact=fact*i
print(f"The factorial of {n} : {fact}")
'''

# 11.wap to create a dictionary with element and its count pair
# l=["yellow","red","black","pink","orange","green","red","pink","yellow"]
# output:--> {'yellow': 2, 'red': 2, 'black': 1, 'pink': 2, 'orange': 1, 'green': 1}

'''
l=["yellow","red","black","pink","orange","green","red","pink","yellow"]
d={}
for i in l:
  d[i]=l.count(i)
print(d)
'''

# 12.wap to find the length of the string without using inbuilt function s="Never Give Up"

'''
s="Never Give Up"
cnt=0
for i in s:
  cnt=cnt+1
print(f"length of {s} is : {cnt}")
'''


# 13.wap to reverse a string without using inbuilt function x="you did it guys"

'''
x="you did it guys"
res=""
for i in x:
  res=i+res
print(res)
'''


# 14.wap to print alternative character from a given string s="hello python"

'''
s="hello python"
for i in range(0,len(s),2):
  print(s[i],end=" ")
'''


# 15.wap to create a dictionary index and word pair s="tomorrow is weekend and non-veg special"
# o/p:-->{0: 'tomorrow', 1: 'is', 2: 'weekend', 3: 'and', 4: 'non-veg', 5: 'special'}

'''
s="tomorrow is weekend and non-veg special"
x=s.split()
print(x)
d={}
for i in range(0,len(x),1):
  d[i]=x[i]
print(d)
'''


# 16.wap to create a dictionary words and its length pair s="tomorrow is weekend and non-veg special"
# o/p:-->{'tomorrow': 8, 'is': 2, 'weekend': 7, 'and': 3, 'non-veg': 7, 'special': 7}

'''
s="tomorrow is weekend and non-veg special"
x=s.split()
print(x)
d={}
for i in x:
  d[i]=len(i)
print(d)
'''


# 17.wap to create a dictionary characters and its corresponding upper case characters s="sunday"
# o/p:-->{'s': 'S', 'u': 'U', 'n': 'N', 'd': 'D', 'a': 'A', 'y': 'Y'}

'''
s="sunday"
d={}
for i in s:
  d[i]=i.upper()
print(d)
'''


# 18.wap to create a dictionary Ascii and character pair l=[89,51,111,77,108,120]
# o/p:-->{89: 'Y', 51: '3', 111: 'o', 77: 'M', 108: 'l', 120: 'x'}

'''
l=[89,51,111,77,108,120]
d={}
for i in l:
  d[i]=chr(i)
print(d)
'''


# 19.wap to  create a list of characters and its Ascii value pair s="sunday"
# o/p:-->[('s', 115), ('u', 117), ('n', 110), ('d', 100), ('a', 97), ('y', 121)]

'''
s="sunday"
l=[]
for i in s:
  l.append((i,ord(i)))
print(l)

'''



# 20.WAp to perform clear() in list without using inbuilt method s=[1,2,3,4,5,7]

'''
s=[1,2,3,4,5,7]
for i in range(0,len(s)):
  del s[0]
print(s)

'''



# 21.wap to create a dictionary with words and its length pair and ends with vowel
# s="Today is Tuesday and attending python session"

'''
s="Today is Tuesday and attending python session"
x=s.split()
d={}
for i in x:
  if i[-1] in "aeiou":
    d.update({i:len(i)})
print(d)
'''

#   # without using built in function

'''
s="Today is Tuesday and attending python session"
x1= s.split()
k={}
for j in x1:
  if j[-1] in "aeiou":
    d[j[-1]]=len(j)
print(k)
'''


# 22.wap to create a dictionary with letter and its words starting with that letter pair
# s="hi hello good morning welcome to python session"
# o/p:-->{'h': ['hi', 'hello'], 'g': ['good'], 'm': ['morning'], 'w': ['welcome'], 't': ['to'], 'p': ['python'], 's': ['session']}

'''
s="hi hello good morning welcome to python session"        # *
x=s.split()
d={}
for i in x:
  if i[0] not in d:
    d[i[0]]=[i]
  else:
    d[i[0]]+=[i]
print(d)

'''


# 23.wap to create a dictionary of characters and its indices pair s="hello python"
# o/p:-->{"h":[0,9],"e":1..........}

'''
s="hello python"
d={}
for i in range(0,len(s)):
  if s[i] not in d:
    d[s[i]]=[i]
  else:
    d[s[i]] += [i]
print(d)
'''


# 24.wap to create a dictionary word and reverse word pair s="tomorrow is weekend and non-veg special"
# o/p:-->{'tomorrow': 'worromot', 'is': 'si', 'weekend': 'dnekeew', 'and': 'dna', 'non-veg': 'gev-non', 'special': 'laiceps'}

'''
s="tomorrow is weekend and non-veg special"
x=s.split()
d={}
for i in x:
  d[i]=i[::-1]
print(d)
'''

# 25.Reverse a list without using any built-in functions and slicing. l = [1, 2, 3, 4]
'''
l = [1, 2, 3, 4]
k=[]
for i in l:
  k=[i]+k
print(k)
'''

#     #       ASSIGNMENT QUESTIONS

# 1.wap to print first and last char of each name in the list
# a=["Sunil","anil","Suresh","Mahesh","Dinesh"]

'''
a=["Sunil","anil","Suresh","Mahesh","Dinesh"]
l=[]
for i in a:
  # print(i)
  l.append((i[0],i[-1]))
print(l)
'''



# 2.wap to create a new list as square of each number of below list
# b=[2,4,5,6,7,1]

'''
b=[2,4,5,6,7,1]
l=[]
for i in b:
  l.append(i**2)
print(l)
'''


# 3.wap if number is even the print its square else print its cube c=[2,4,5,3,7,9]

'''
c=[2,4,5,3,7,9]
for i in c:
  if i%2==0:
    print(i**2,end=" ")
    print()
  else:
    print(i**3,end=" ")
'''



# 4.wap to create a list with square and cube of each numbers d=[2,4,5,1,8,9,10]
# o/p-->[(4, 8), (16, 64), (25, 125), (1, 1), (64, 512), (81, 729), (100, 1000)]

'''
d=[2,4,5,1,8,9,10]
l=[]
for i in d:
  l.append((i**2,i**3))
print(l)
'''


# 5.wap to create a new list of reversing each name from the list
# names=["prince","Rekha","Madhu","Sindhu","denga","manga"]

'''
names=["prince","Rekha","Madhu","Sindhu","denga","manga"]
l=[]
for i in names:
  l.append((i[::-1]))
print(l)
'''



# 6.wap to create a new list, of individual and collection data type from list
# data=[20.12,True,[10,20],"super",{1,2},{"a":10},100,(8,9)]

'''
data=[20.12,True,[10,20],"super",{1,2},{"a":10},100,(8,9)]
individual=[]
collection=[]
for i in data:
  if isinstance(i,(int,float,complex,bool)):
    individual.append(i)
  else:
    collection.append(i)
print(individual)
print(collection)
'''



# 7.wap to print author name in books dictionary
# books={"love story":["Harish",30],"biography":["padam",150],"animals":["vimala",75]}

'''
books={"love story":["Harish",30],"biography":["padam",150],"animals":["vimala",75]}
for i in books:
  print(i,end=" ")
  k=books.values()
print((k[0]))                                                           # ERROR
'''



# 8.wap to create a dictionary characters and its count pair
# char=["a","M","i","A","M","I","i","H","a","H"]

'''
char=["a","M","i","A","M","I","i","H","a","H"]
d={}
for i in char:
  d[i]=char.count(i)
print(d)

'''


# 9.wap to group fruit name and country pair d={"apple":45,"mango":67,"cherry":90,"berry":23}      # NOT DONE
# p={"Kashmir":"India","America":"us","UK":"Toronto","Africa":"Uganda"}

'''
d={"apple":45,"mango":67,"cherry":90,"berry":23}
p={"Kashmir":"India","America":"us","UK":"Toronto","Africa":"Uganda"}
for i in zip(d.keys(),p.values()):
     print(i,end=" ")

'''


# 10.wap to group fruit name and country pair only if a fruit is even length d={"apple":45,"mango":67,"cherry":90,"berry":23}
# p={"Kashmir":"India","America":"us","UK":"Toronto","Africa":"Uganda"}

'''
d={"apple":45,"mango":67,"cherry":90,"berry":23}
p={"Kashmir":"India","America":"us","UK":"Toronto","Africa":"Uganda"}
d={}
# for i in d:
#   for j in p:
#     if d[i]%2==0:
#       print({i:p[j]})

for i in zip(d.keys(),p.values()):
     if len(i)%2==0:
          d=d+[(l[i]),(l[i])
          print(i,end=" ")

'''

# 11.wap to sum of same index element from l1, l2, l3

'''
l1 = [10, 20, 30, 40]
l2 = [78, 44, 11, 99]
l3 = [1, 2, 3, 4]
l=[]
# for i in zip(l1,l2,l3):
#   sm1=l1[0]+l2[0]+l3[0]
#   sm2= l1[1] + l2[1] + l3[1]
#   sm3= l1[2] + l2[2] + l3[2]
#   sm4= l1[3] + l2[3] + l3[3]
#   l.append((sm1,sm2,sm3,sm4))
# print(l)

for i in range(0,len(l1)):
     l.append((l1[i]+l2[i]+l3[i]))
print(l)

'''

# 12.wap to pair values of both dictionary
# d = {"apple": 45, "mango": 67, "cherry": 90, "berry": 23}
# p = {"Kashmir": "india", "America": "us", "UK": "Toronto", "Africa": "Uganda"}

'''
d = {"apple": 45, "mango": 67, "cherry": 90, "berry": 23}
p = {"Kashmir": "india", "America": "us", "UK": "Toronto", "Africa": "Uganda"}
k={}
for i in zip(d.values(),p.values()):
     print(i,end=" ")
'''



# 13. WAP to print sum of internal and external list
# l = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# output: --> # internal = 6, 15, 24 # external --> 45

'''
l = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
re=[]
for i in l:
    print(i)
'''


# 14.wap to using this list get the below output
# l = ['sun flower', 'Lilly flower', 'Marigold flower', 'lion animal', 'tiger animal', 'eagle bird', 'snake animal','lotus flower', 'pigeon bird']
# o / p: -->{'flower': ['sun', 'Lilly', 'Marigold', 'lotus'], 'animal': ['lion', 'tiger', 'snake'],'bird': ['eagle', 'pigeon']}

# l = ['sun flower', 'Lilly flower', 'Marigold flower', 'lion animal', 'tiger animal', 'eagle bird', 'snake animal',
#      'lotus flower', 'pigeon bird']
# d={}
# for i in l:
#     for j in i:
#         print(i)




'''
l=[1,2,3]
# for i in enumerate(l):
#      print(i,end=" ")
#
print(str(reversed(l)))

'''

'''
# 1.wap to Sum of numbers
s = 'Sony12India567pvt21ltd'
sm=0
for i in s:
     # print(i,end=" ")
     if i.isdigit():
          sm=sm+int(i)
print(sm)

'''

'''
# 2.Print all the missing numbers from 1-10 in the below list
l = [1, 2, 3, 4, 6, 7, 10]
for i in range(1,11,1):
     if i not in l:
          l.insert(i-1,i)
print(l)

'''



# 3.WAP to remove duplicates from the list without using inbuilt function

'''
d=[1,2,3,4,5,6,7,1,2,3,4]
l=[]
for i in d:
     if i not in l:
          l.append(i)
print(l)
'''

# 4.wap to replace all the character with "-" if the characters occurs more than once in a string
# s="hellohai"
# o/p---->-e--o-ai

'''
s="hellohai"
s1=""
for i in s:
     if s.count(i)>1:
          s1=s1+i
          s1.replace(i,"-")
print(s1)

s="hellohai"
s1=""
for i in s:
     if s.count(i)>1:
          s1=s1+i
          s1.replace(i,"-")
     else:
          s1=s1+i
print(s1)

'''

# 5.WAP to print all numeric values in a list

'''
l = ['apple', 123, 'google', '45.6', 'yahoo', [1,2,3],True, (1,3,7), 6+3j]
for i in l:
     if isinstance(i,(int,float,complex,bool)):
          print(i,end=" ")
'''








# PRACTICE










# 1.wap to print the number form 1 -20 segregate even and odd number into list

"""
even=[]
odd=[]
for i in range(1,20+1,1):
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print(even)
print(odd)

"""



# 3.wap to capitalize only the first letter of every word in the given list

'''
l=["vaidegi","rahul","shivam","kapil","patil"]
for i in l:
    print(i.capitalize())
'''


# 2.wap to extract vowels and digits in a string
"""
s="hello123"
for i in s:
    if i in "aeiou" or i.isdigit():
        print(i,end=" ")

"""



# 5.wap to extract only individual data types from the list and sum all the individual data types

'''
l=["hello",1,23.4,5+6j,"guys",[2,3,4],True,False]
sm=0
for i in l:
    if isinstance(i,(int,float,complex,bool)):
        print(i)
        sm=sm+i
print(sm)

'''


# 6.wap to print the count of alphabets and numbers and space in the given string

"""
s="india got the independence in the year 1947"
cnt_alpha=0
cnt_digit=0
cnt_space=0
for i in s:
    if i.isalpha():
        cnt_alpha+=1
    elif i.isdigit():
        cnt_digit+=1
    else:
        cnt_space+=1
print(cnt_alpha)
print(cnt_digit)
print(cnt_space)
"""


# 7.wap to check how many words are present in the given sentence

'''
s="hello world sentence"
x=s.split()
cnt=0
for i in x:
    cnt=cnt+1
print(cnt)

'''


'''
s="hello world sentence"
cnt=0
for i in s:
    cnt=cnt+1
print(cnt)
'''



# 8.wap to create a dictionary and print the characters and its Ascii value pair

"""
s="hello world"
d={}
for i in s:
    d[i]=ord(i)
print(d)

"""


# 9.wap to create a dictionary and traverse into it and if the
# length is even print as it else reverse it

'''
names=["apple","google","yahoo","microsoft","gmail","walmart"]
d={}
for i in names:
    if len(i)%2==0:
        d[i]=i
    else:
        d[i]=i[::-1]
print(d)

'''


# 10.wap to print series of factorial(take user input)

'''
f=eval(input("Enter any number : "))
fct=1
for i in range(1,f+1):
    fct=fct*i
print(fct)
'''

# 11.wap to create a dictionary with element and its count pair

'''
l=["yellow","red","black","pink","orange","green","red","pink","yellow"]
d={}
for i in l:
    d[i]=l.count(i)
print(d)

'''


# 12.wap to find the length of the string without using inbuilt function

"""
s="Never Give Up"
l=0
for i in s:
    l=l+1
print(l)

"""


# 13.wap to reverse a string without using inbuilt function

x="you did it guys"
rev=" "
for i in x:
    rev=i+rev
print(rev)





