#wp to print index and element pair

'''
l = ["amazon", "flipkart", "ebay", "insta", "twitter", "meta"]
for i in enumerate(l):
    print(i)
'''


# wp to print even index word from a list

'''
l = ["amazon", "flipkart", "ebay", "insta", "twitter", "meta"]
for i,j in enumerate(l):
    # print(i,end=" ")
    if i%2==0:
        print(i,j)
'''

#    # ZIP(ITRABLE)
'''
l1 = [10, 56, 23, 89]
l2 = [78, 44, 89, 45]
l3 = [3, 27, 82, 98]
# print(zip(l1, l2, l3))
print(list(zip(l1,l2,l3)))
print(tuple(zip(l1,l2)))
'''

'''
s = "hello"
p = "byeee"
print(list(zip(s,p)))
'''

'''
# grouping different type of data types
s = "hello"
l = [10, 20, 30]
t = (11, 22, 33)
print(list(zip(s,l,t)))
'''

# # example on enumerate and zip

'''
s = "python"
j = "javama"
print(list(enumerate(zip(s,j))))

'''

'''
l = [11, 22, 88, 99, 55, 66]
t = ["number", "float", "digit", "decimal"]
print(list(enumerate(zip(l,t))))

'''


# # example on zip_longest

from itertools import zip_longest
'''
l = [11, 22, 88, 99, 55, 66]
t = ["number", "float", "digit", "decimal"]
print(list(zip_longest(l,t)))

'''


# example on user defined fillvalue

'''
l = [10, 20, 30, 90, 44]
t = (11, 22, 33)
print(list(zip_longest(l,t,fillvalue=111)))

'''

# range ()
'''
s="programming"
print(len(s))
for i in range(0,len(s)+1,1):
    print(i,end=" ")
print()
# s="programming"
print(list(enumerate(s)))

'''

# # reversed
'''
s="programming python"
print(list(reversed(s)))

for i in reversed(s):
    print(i,end=" ")
'''

# wap to create a dictionary print character with their ascii values

'''
s="programming"
d={}
for i in s:

    d[i]=ord(i)
print(d)

        # OR

s="programming"
d={}
for i in s:
    d.update({i:ord(i)})
print(d)

'''

# # LEVEL ONE PROGRAMS




# 3.wap to capitalize only the first letter of every word in the given list

'''
l=["vaidegi","rahul","shivam","kapil","patil"]
for i in l:
    # print(i,end=" ")
    print(i.capitalize())

'''


# 5 .wap to extract only individual data types from the list and sum all the individual data types

'''
l=["hello",1,23.4,5+6j,"guys",[2,3,4],True,False]
sm=0
for i in l:
    if isinstance(i,(int,float,complex,bool)):
        sm=sm+i
print(sm)
'''


# 6.wap to print the count of alphabets and numbers and space in the given string

'''
s="india got the independence in the year 1947"
cnt_alpha=0
cnt_num=0
cnt_space=0
for i in s:
    if i.isalpha():
        cnt_alpha=cnt_alpha+1
    elif i.isdigit():
        cnt_num+=1
    else:
        cnt_space+=1
print(cnt_alpha)
print(cnt_num)
print(cnt_space)
'''


# 7.wap to check how many words are present in the given sentence

'''
s="hello world sentence"
x=s.split()
print(x)
cnt=0
for i in x:
    cnt=cnt+1
print(cnt)

'''

# 8.wap to create a dictionary and print the characters  and its Ascii value pair

'''
# s="hello world"
s="python programming"
d={}
for i in s:
    d[i]=ord(i)
print(d)

        # OR
d2={}
for k in s:
    d2.update({k:ord(k)})
print(d2)

'''


# 9.wap to create a dictionary and traverse into it and if the length is even print as it else reverse it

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
f=eval(input("Enter any number: "))
fact=1
for i in range(1,f+1,1):
    fact=fact*i
print(fact)
'''



# 11.wap to create a dictionary with element and its count pair
# l=["yellow","red","black","pink","orange","green","red","pink","yellow"]
# output:-->
# {'yellow': 2, 'red': 2, 'black': 1, 'pink': 2, 'orange': 1, 'green': 1}

'''
l=["yellow","red","black","pink","orange","green","red","pink","yellow"]
d={}
for i in l:
    d[i]=l.count(i)
print(d)

    # OR
k={}
for j in l:
    k.update({j:l.count(j)})
print(k)

'''


# 12.wap to find the length of the string without using inbuilt function

'''
s="Never Give Up"
# s="hii hello good evening its a python programming class"
x=s.split()
print(x)
cnt=0
for i in x:
    cnt=cnt+1
print(cnt)

'''


# 13.wap to reverse a string without using inbuilt function

'''
x="you did it guys"
s=""
for i in x:
    s=i+s
print(s)
'''


# 14.wap to print alternative character from a given string

'''
s="hello python"
for i in range(0,len(s),2):
    print(s[i],end=" ")
'''


# 15.wap to create a dictionary index and word pair

'''
s="tomorrow is weekend and non-veg special"
x=s.split()
# print(x,end=" ")
d={}
for i in range(0,len(x)):
    # d.update({i:x[i]})
    d[i]=x[i]
print(d)
'''


# 16.wap to create a dictionary words and its length pair

'''
s="tomorrow is weekend and non-veg special"
x=s.split()
# print(x,end=" ")
d={}
for i in range(0,len(x)):
    d[x[i]]=len(x[i])
print(d)
'''


# 17.wap to create a dictionary characters and its corresponding upper case characters
# s="sunday"
# o/p:-->{'s': 'S', 'u': 'U', 'n': 'N', 'd': 'D', 'a': 'A', 'y': 'Y'}

'''
s="sunday"
d={}
for i in s:
    # print(i)
    d[i]=i.upper()
print(d)
'''



# 18.wap to create a dictionary Ascii and character pair

'''
l=[89,51,111,77,108,120]
d={}
for i in l:
    d[i]=chr(i)
print(d)

'''


# 19.wap to  create a list of characters and its Ascii value pair

'''
s="sunday"
l=[]
for i in s:
    l.append((i,ord(i)))
print(l)
'''


# 20.WAp to perform clear() in list without using inbuilt method

'''
s=[1,2,3,4,5,7]
for i in range(0,len(s)):
    del s[0]
print(s)
'''

# 21.wap to create a dictionary with words and its length pair and ends with vowel

'''
s="Today is Tuesday ande attending pythoni session"
x=s.split()
# print(x,end=" ")
d={}
for i in x:
    if i[-1] in "aeiou":
        d.update({i:len(i)})
print(d)
'''


# 22.wap to create a dictionary with letter and its words starting with that letter pair

'''
s="hi hello good morning welcome to python session"
x=s.split()
# print(x,end=" ")
d={}
for i in x:
   if i[0] not in d:
       d[i[0]]=[i]
   else:
       d[i[0]]+=[i]
print(d)
'''



# 23.wap to create a dictionary of characters and its indices pair
# s="hello python"
# o/p:-->{"h":[0,9],"e":1..........}

'''
s="hello python"
d={}
for i in range(0,len(s)):
    if s[i] not in d:
        d[s[i]]=[i]
    else:
        d[s[i]]+=[i]
print(d)

'''


# 24.wap to create a dictionary word and reverse word pair
# s="tomorrow is weekend and non-veg special"
# o/p:-->{'tomorrow': 'worromot', 'is': 'si', 'weekend': 'dnekeew', 'and': 'dna', 'non-veg': 'gev-non', 'special': 'laiceps'}

'''
s="tomorrow is weekend and non-veg special"
x=s.split()
# print(x,end=" ")
d={}
for i in x:
    d[i]=i[::-1]
print(d)

'''


# 25.Reverse a list without using any built-in functions and slicing.

'''
l = [1, 2, 3, 4]
l2=[]
for i in l:
    l2=[i]+l2
print(l2)

'''



#             ^  ASSIGNMENT QUESTIONS  ^


# 1.wap to Sum of numbers

'''
s = 'Sony12India567pvt21ltd'
sm=0
for i in s:
    if i.isdigit():
        sm=sm+int(i)
print(sm)

'''


# 2.Print all the missing numbers from 1-10 in the below list
'''
l = [1, 2, 3, 4, 6, 7, 10]
for i in range(1,len(l)+1):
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
     else:
          s1=s1+i
print(s1)

'''



#         &  For loop questions day---->3  &


# 1.wap to print first and last char of each name in the list

'''
a=["Sunil","anil","Suresh","Mahesh","Dinesh"]
for i in a:
    # print(i)
    print(i[0],i[-1])
'''


# 2.wap to create a new list as square of each number of below list

'''
b=[2,4,5,6,7,1]
sq=[]
for i in b:
    sq.append((i**2))
print(sq)
'''


# 3.wap if number is even the print its square else print its cube

'''
c=[2,4,5,3,7,9]
sq=[]
cube=[]
for i in c:
    if i%2==0:
        sq.append((i**2))
    else:
        cube.append((i**3))
print(sq)
print(cube)
'''


# 4.wap to create a list with square and cube of each numbers
# d=[2,4,5,1,8,9,10]
# o/p-->[(4, 8), (16, 64), (25, 125), (1, 1), (64, 512), (81, 729), (100, 1000)]

'''
d=[2,4,5,1,8,9,10]
l=[]
for i in d:
    l.append((i**2,i**3))
print(l)
'''

# 5.wap to create a new list of reversing each name from the list

'''
names=["prince","Rekha","Madhu","Sindhu","denga","manga"]
print(list(reversed(names)))

#   # OR

res=[]
for i in names:
    # print(i,end=" ")
    res=[i]+res
print(res)

'''



# 6.wap to create a new list, of individual and collection data type from list
# data=[20.12,True,[10,20],"super",{1,2},{"a":10},100,(8,9)]




# 7.wap to print author name in books dictionary
'''
books={"love story":["Harish",30],"biography":["padam",150],"animals":["vimala",75]}
for i in books.items():
    # print(i,end=" ")
    print(i[1][0])
'''
'''
books={"love story":["Harish",30],"biography":["padam",150],"animals":["vimala",75]}
for i in books.items():
    # print(i)
    print(i[1][0])
'''

# 7.wap to print author name in books dictionary

'''
books={"love story":["Harish",30],"biography":["padam",150],"animals":["vimala",75]}
for i in books.items():
    # print(i)
    print(i[1][0],end=" ")

'''


# 8.wap to create a dictionary characters and its count pair
'''
char=["a","M","i","A","M","I","i","H","a","H"]
d={}
for i in char:
    # print(i)
    if i not in d:
        d[i]=char.count(i)
print(d)

# 14.wap to using this list get the below output
# l = ['sun flower', 'Lilly flower', 'Marigold flower', 'lion animal', 'tiger animal', 'eagle bird', 'snake animal','lotus flower', 'pigeon bird']
# o / p: -->{'flower': ['sun', 'Lilly', 'Marigold', 'lotus'], 'animal': ['lion', 'tiger', 'snake'],'bird': ['eagle', 'pigeon']}
'''


'''
l = ['sun flower', 'Lilly flower', 'Marigold flower', 'lion animal', 'tiger animal', 'eagle bird', 'snake animal',
     'lotus flower', 'pigeon bird']
d={}
for i in l:
    x=i.split()
    print(i)
    if x[1] not in d:
        d[x[1]]=[x[0]]
    else:
        d[x[1]]+=[x[0]]
print(d)
'''




# l = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# 13. WAP to print sum of internal and external list
# l = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# output: --> # internal = 6, 15, 24 # external --> 45

'''
l = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
res=[]
for i in l:
    sm_of_internals=0
    # print(i,end=" ")
    for j in i:
        # print(j)
        sm_of_internals=sm_of_internals+j
    res.append(sm_of_internals)
print(res)
'''

'''
l = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
sm_of_ex=0
for i in l:
    for j in i:
        sm_of_ex=sm_of_ex+j
print(sm_of_ex)


l = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
sm_of_ex=0
for j in l:
    for z in j:
        sm_of_ex=sm_of_ex+z
print(sm_of_ex)

'''


# 12.wap to pair values of both dictionary

'''
d={"apple":45,"mango":67,"cherry":90,"berry":23}
p={"Kashmir":"india","America":"us","UK":"Toronto","Africa":"Uganda"}

for i in zip(d.values(),p.values()):
    print(i,end=" ")

'''

# 11.wap to sum of same index element from l1,l2,l3

'''
l1=[10,20,30,40]
l2=[78,44,11,99]
l3=[1,2,3,4]
l=[]
for i in range(0,len(l1)):
    # print(i,end=" ")
    l.append(l1[i]+l2[i]+l3[i])
print(l)
'''

# 10.wap to group fruit name and country pair only if a fruit is even length

'''
d={"apple":45,"mango":67,"cherry":90,"berry":23}
p={"Kashmir":"India","America":"us","UK":"Toronto","Africa":"Uganda"}
for i in zip(d.keys(),p.values()):
    print(i,end=" ")
'''

'''
d={"apple":45,"mango":67,"cherry":90,"berry":23}
p={"Kashmir":"India","America":"us","UK":"Toronto","Africa":"Uganda"}
# s={}
for i in zip(d.keys(),p.values()):
        # print(i)
        if len(i[0])%2==0:
            print(i,end=" ")

'''