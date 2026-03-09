#                        # while loop

#wap to print 1 to 10

# i=1                              #---------> start condition
# while i<=10:                     #---------> stop condition
#     print(i, end=" ")            #---------> statement      # end : to output in row format
#     i=i+1                        #---------> updation       # incrementation : s

# once condition become false it will terminate the code

# # wap to print 10 to 1 to 10 in reverse
# s=10
# while s>=1:

#     print(s,end=" ")
#     s=s-1

#3 wap to print 0 to 20 even numbers

# s=0
# while s<=20:
#     print(s)
#     s = s + 2
#
#     # or
# k=0
# while k<=20:
#     if k%2==0:
#         print(k, end=" ")
#     k=k+1


# for odd
# k=0
# while k<=20:
#     if k%2==1:
#         print(k,end=" ")
#     k=k+1

# wap to print 1 to 20 even and odd numbers in a different list
# even=[]
# odd=[]
# s=1
# while s<=20:
#     if s%2==0:
#         even.append(s)
#         # print(even,end=" ")
#     else:
#         odd.append(s)
#         # print(odd,end=" ")
#     s=s+1
#
# print(even)
# print(odd)

# wap to print even positional character in a the given strin
# s="Evneing Batch"
# print(len(s))
# i=0
# while i<len(s):
#     # print(i,end=" ")
#     print(s[i],end=" ")
#     i=i+2


    # or
# i=0
# while i<=len(s)-1:
#     print(s[i],end=" ")
# i=i+2


#
# i=65
# while i<=90:
#     print(chr(i),end=" ")
#     i=i+1
#     # print(chr(i))

            # or
# i=ord("A")
# while i<

        # for lowercase
# i=ord("a")
# while i<=ord("z"):
#     print(chr(i),end=" ")
#     i=i+1

    # or
# wap to print the names only if the length of the name is even
# l=["vaidegi","ashwini","patil","srinidhi","susmitha","rahul","priyanka","usha"]
# i=0
# while i<len(l)-1:                   #  l[i]:--> l("vaidegi")%2==0
#     if len(l[i])%2==0:
#         print(l[i])
#     i=i+1




# 5. wap to print 1 to 20 even and odd numbers in different list
# even=[]
# odd=[]
# s=0
# while s<=20:
#     if s%2==0:
#         even.append(s)
#     else:
#         odd.append(s)
# print(even)
# print(odd)




'''

LOOPING STATEMENT : Lopping means repetation process

there are two types
1. while loop
2.for loop

1. while loop is executed until condition becomes True , when False it will terminate the code execution

steps to use while loop :

step 1 :start condition
step 2 :stop condition :
                statement 1
                statement 2
step 3 :updation (increment or decrement)

while loop also have 2 subtypes :
1. finite loop
2. infite loop

'''


# 1. wap to print 1 to 10

# s=1
# while s<=10:
#     print(s, end=" ")           # end= : to print output in row form
#     s=s+1


'''
s=1                       #start condition----->1
while s<10:              #stop condition------>2
   print(s,end=" ")             #statement
   s=s+1                     #updation-----> start=start+1  or start+=1

'''

"""
Tracing Part


i----->1 <=10-------->True
i+1=  1+1=2


2<=10-------->True


i+1= 2+1=3


3<=10--------->True


i+1= 3+1=4


4<=10------->True


i+1 = 4+1=5
5<=10------>True


i+1= 5+1=6


6<=10------>True


i+1= 6+1=7
7<=10----->True


i+1= 7+1=8


8<=10------>True


i+1= 8+1=9


9<=10------->True


i+1= 9+1=10


10<=10------->True


i+1= 10+1=11
11<=10------->False   once condition become False it will terminate the loop


o/p----->1 2 3 4 5 6 7 8 9 10

"""

# 2. wap to print 10 to 1

# s=10
# while s>=1:
#     print(s,end=" ")
#     s=s-1


# 3. wap to print 0 to 20 even numbers

# s=0
# while s<=20:
#     if s%2==0:
#         print(s,end=" ")
#     s=s+1

#   # OR
# s=0
# while s<=20:
#     print(s,end=" ")
#     s=s+2


# 4. wap to print 0 to 20 only odd numbers

# s=0
# while s<=20:
#     if s%2==1:
#         print(s,end=" ")
#     s=s+1

# # 5. wap to print 1 to 20 even and odd numbers in different list
# even=[]
# odd=[]
# s=0
# while s<=20:
#     if s%2==0:
#         even.append(s)
#     else:
#         odd.append(s)
# print(even)
# print(odd)


# 6. wap to print even positional character in a string
'''
print(s[0])  #E      print(s[i])
print(s[1])  #v     print(s[i])
"""
o/p--->E e i g B t h
"""
'''
# s="Evening Batch"
# i=0
# while i<=13-1:         # OR i<13
#     print(s[i],end=" ")
#     # indexing : ----> var_name[position]
#     i=i+2       # E e i g B t h

#           # OR

# s="Evening Batch"
# i=0
# while i<=len(s)-1:             # OR while i<len(s):
#     print(s[i],end=" ")
#     i=i+2

"""
while doing program it will showing index error if we mention <= that time we have to mention -1 
because indexing will start from 0 not 1
 """

# 7. wap to print of A to Z series
# s=65
# while s<=90:
#     print(chr(s),end=" ")
#     s=s+1
#
#     #
#
# s=ord("A")
# while s<=ord("Z"):
#     print(chr(s),end=" ")
#     s=s+1

# 8. wap to print of a to z
# s=97
# while s<=122:
#     print(chr(s),end=" ")
#     s=s+1

    # OR

# s=ord("a")
# while s<=ord("z"):
#     print(chr(s),end=" ")
#     s=s+1

# 9. wap to print the names only if the length of the names is even
#l=["vaidegi","ashwini","patil","srinidhi","susmitha","rahul","priyanka","usha"]
#     0         1        2         3          4        5         6        7

l=["vaidegi","ashwini","patil","srinidhi","susmitha","rahul","priyanka","usha"]

# s=0                     # s:---> position : ----> 1
# while s<len(l):
#     if len(l[s])%2==0:
#         print(l[s])
#     s=s+1

"""
print(len(l[0]))  #7
print(len(l[1]))  #7
print(len(l[2])) #5
print(len(l[3]))  #8
print(len(l[4]))  #8
print(len(l[5])) #5
print(len(l[6])) #8

if 7%2==0;----->F
if 7%2==0  ---->F
if 5%2==0----->F
if 8%2==0----->T
srinidhi
susmitha
priyanka
usha
"""



#            #  WHILE LOOP PROGRAMS

# 1. wap to print series of 20 natural numbers
# NATURAL NUMBER : set of positive  numbers start from 1 to infinity
# not include 0 and negative numbers

# s=1
# while s<=20:
#     print(s,end=" ")
#     s=s+1

# 2. wap to print series of upper case characters

# s=65
# while s<=90:
#     print(chr(s),end=" ")
#     s=s+1


# 3. wap to print series of lower case character

# s=97
# while s<=122:
#     print(chr(s),end=" ")
#     s=s+1

# 4. wap to print both uppercase and lowercase series
# u=65
# l=97
# while u<=90 and l<=122:
#     print(chr(u),end=" ")
#     print(chr(l),end=" ")
#     u=u+1
#     l=l+1

# 5. wap to print series of even numbers  till 20 in reverse order

# s=20
# while s>=1:
#     if s%2==0:
#         print(s,end=" ")
#         s=s-2


# 6. wap to count  numbers of occurences specified elements in collection
# s = 'Hello guys Good morning python is a programming language'

# s = 'Hello guys Good morning python is a programming language'
# c=eval(input("Enter any character : "))
# i=0
# cnt=0
# while i<=len(s)-1:
#     if c==s[i]:
#         cnt=cnt+1
#         print(s[i])
#     i=i+1
# print(f"searching the character {c} total time present {cnt}")

# 7.wap to print even positional characters in the given string
# s="hello world"
# print(len(s))
# i=0
# while i<=11-1:
#     print(s[i],end=" ")
#     i=i+2

#     # OR
# s="hello world"
# i=0
# while i<len(s):
#     print(s[i],end=" ")
#     i=i+2

# 8.wap to display the position of the substring
# c="Helo world"
# s=eval(input("Enter any string : "))
# i=0
# c=0
# while i<=len(c)-1:
#     if s==c[i]:
#         print(i)
#     i=i+1


#9.wap to print the number Table by using data given by user (take user input)
#expected output:-->2*1=2  2*2=4............2*10=20
# c=1
# t=eval(input("Enter  number: "))
# s=t
# while c<=10:
#         res = 2 * c
#         print(F"{s}*{c}={res}")
#         c=c+1
#        OR
#
# t=eval(input("Enter  number: "))
# i=1
# while i<=10:
#     print(f"{t} * {i} = {t*i}")
#     i=i+1

#10.wap to print the names only if the length of the names is even
# l=["vaidegi","ashwini","patil","srinidhi","susmitha","rahul","priyanka","usha"]
# s=0
# while s<=len(l)-1:
#     print(l[s],end=" ")
#     s=s+2


#11.wap to print the elements which in tuple, print only the if it is collection data types
# values=(10,2.5,[10,20],"hero", True,(3,4,5),{2,7},{90:"super"})
# print(len(values))
# s=0
# a=eval(input("Enter any value from values : "))
# while s<=len(values)-1:
#     if isinstance(values[s],(list,tuple,str,dict,set)):
#         print(f"{values[s]} is collection data type ",end=" ")
#         s=s+1

# values=(10,2.5,[10,20],"hero", True,(3,4,5),{2,7},{90:"super"})     # ERROR
# print(len(values))
# s=0
# while s<=len(values)-1:
#     if isinstance(s,(list,tuple,str,dict,set)):
#         # print(f"{s} is collection data type ",end=" ")
#         print(values[s],end=" ")
#     s=s+1


#12.wap to print the name which is starting with vowel in the given list
# names=["agra","bangalore","mumbai","pune","indore","isha","eshwar","surat"]
# # print(len(names))
# s=0
# while s<=len(names)-1:
#     if names[s][0] in  "aeiouAEIOU":
#         print(names[s],end=" ")
#     s=s+1

#13.wap to print sum of numbers in the list
# ttl =0
# l=[2,4,6,7,8,9]
# s=0
# while s<=1:
#     ttl=ttl+l[s]
#     # print(f"sum of {l} : ",ttl)
#     s=s+1
# print(f"sum of {l} : ",ttl)


#14.wap to extract only vowels and digits from the given string
# s="hellopython123"
# print(len(s))
# i=0
# while i<len(s):
#     if s[i] in "aeiou" or s[i].isdigit():
#         print(s[i],end=" ")
#     i=i+1


# 15.wap to iterate inside the list check if it is having nested list if yes merge it
# list1 = ["hello", 10, 20.55, True, False, "hai", "bye", [False, "goodnight", "enjoy the holiday"]]
# # excepted output:-->list1=["hello",10,20.55,True,False,"hai","bye",False,"goodnight","enjoy the holiday"]
# list1=["hello",10,20.55,True,False,"hai","bye",[False,"goodnight","enjoy the holiday"]]
# list1 = ["hello", 10, 20.55, True, False, "hai", "bye", [False, "goodnight", "enjoy the holiday"]]
# i=0
# while i<len(list1):
#     if isinstance(list1[i],list):
#         x=list1.pop()
#         print(x)
#
#         y=x+list1
#         print(y)
#     i=i+1

# 16. wap if a names ends with vowels then reverse a names else print its length
# names = ["Kumar", "Lakita", "Umesh a", "Priyanka"]
# s=0
# while s<=len(names)-1:
#     if (names[s][-1]) in "aeiouAEIOU":
#         print(names[s][::-1])
#     else:
#         print(len(names[s]))
#     s=s+1

# 17.wap to print all individual data type from list data=[34,"hai",3+4j,(1,2),{3,4},False,3.4]
# data=[34,"hai",3+4j,(1,2),{3,4},False,3.4]
# print(len(data))
# s=0
# while s<len(data):
#     if (isinstance(data[s],(int,float,complex,bool))):
#         print(data[s],end=" ")
#     s=s+1

# 18.wap to print each characters from a string
# s="python masters"
# i=0
# while i<=len(s)-1:
#     print(s[i],end=" ")
#     i=i+1


#
# a=[35,5,70,45,111,123]
# i=0
# while i<len(a):
#     if a[i]%5==0:
#         print(a[i],end=" ")
#     i=i+1


