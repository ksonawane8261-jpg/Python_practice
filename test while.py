from html.entities import entitydefs
from tkinter.font import names

#                     While test programs

# 1. print numbers from 1 to 10

# i=0
# while i<=10:
#     print(i,end=" ")
#     i+=1
#
# print()
#
# # 2.	print numbers from 10 to 1
#
# i=10
# while i>=0:
#     print(i,end=" ")
#     i-=1
#
# print()
#
# # 3.wap to print even numbers from zero to 50
#
# i=0
# while i<=50:
#     print(i,end=" ")
#     i=i+2
#
# print()
#
# # 4. wap to print odd numbers from 0 to 50
# i=0
# while i<=50:
#     if i%2==1:
#         print(i,end=" ")
#     i=i+1
#
# print()

# 5. wap to iterate over a string and print each character separating by ",".

# a=eval(input("enter any string : "))
# i=0
# while i<len(a):
#     print(f"{a[i]},",end=" ")
#     i=i+1


print()


# 6.write a program to print alternative character of a string.

# s=eval(input("Enter any string : "))
# i=0
# while i<len(s):
#     print(f"Alternative character of {s} is {s[i]} ")
#     i=i+2

# print()

# 7. wap to read a string from user and print each character in both forward and reverse direction.

# s=eval(input("Enter any string : "))
# i=0
# while i<len(s):
#     print(s[i],end=" ")
#     i=i+1
#
# print()
#
# i=len(s)-1
# while i>=0:
#     print(s[i],end=" ")
#     i=i-1

# 8.write a program to print all the vowels present inside a given string.

# a=eval(input("Enter any string : "))
# i=0
# while i<len(a):
#     if a[i] in "AEIOUaeiou":
#         print(f"Vowels present inside {a} are {a[i]}")
#     i=i+1

# print()


# 9. wap to display all positions of substrings in a given main string.         # ERROR

# s1="Python programming language"
# s=eval(input("Enter any string : "))
# i=0
# while i<=len(s1)-1:
#     if s in s1:
#         print(s[i],end=" ")
#     i=i+1


# 10.	wap to reverse the order of words from the sentence.       # NOT DONE

# str2=eval(input("Enter any string : "))
# l=str2.split()
# str3=""
# c=len(l)-1
# while 0<=c:
#     str3+=l[c]+" " # str3=str3+l[c]+" "
#     c-=1
# print(str3)

# s=eval(input("Enter any  sentence : "))
# s1=""
# i=len(s)
# while 0<len(s):
#     s1=s1+s1


# 11.	wap to print all the consonents from the given string.

# s=eval(input("Enter any string : "))
# i=0
# while i<len(s):
#     if s[i] not in "AEIOUaeiou":
#         print(s[i],end=" ")
#     i=i+1


# 12.	wap to print sum of digits from the given string.
# a=eval(input("Enter any string : "))
# i=0
# sm=0
# while i<len(a):
#     if a[i] in "0123456789":
#         sm=sm+int(a[i])
#     i=i+1
# print(sm)

#13.	wap to iterate over a string and print each character twice # which one is correct way

# s=eval(input("Enter any string : "))
# i=0
# while i<len(s):
#     print(s[i]*2,end=" ")
#     i=i+1

#     # OR

# s=eval(input("Enter any string : "))
# i=0
# while i<len(s):
#     tt=s[i],s[i]
#     print(tt)
#     i=i+


# 14.	wap to reverse internal content of each word.

# str1=eval(input("Enter a sentence : "))
# l=str1.split()                          # why we split the string
# str2=""
# i=0
# while i<len(l):
#     str2=str2+l[i][::-1]+" "
#     i=i+1
# print(str2)


# 15.	wap to print the characters in odd position and even position separately

# even=""
# odd=""
# s=eval(input("Enter any string : "))
# i=0
# while i<len(s):
#     if i%2==0:
#         even=even+s[i]
#         i=i+1
#     else:
#         odd=odd+s[i]
#         i=i+1
# print(f"even position characters are : {even}")
# print(f"odd position characters are : {odd}")


# 16. wap to merge 2 characters of 2 strings into a single string by taking characters 	alternatively.
# (s1 = good, s2 = well o/p: gwoeoldl)         # logic issue

# s1=eval(input("Enter 1st string : "))
# s2=eval(input("Enter 2nd string : "))
# s3=""
# i=0
# j=0
# while i<len(s1) or i<len(s2):
#     if i<len(s1):
#         s3=s3+s1[i]
#         i=i+1
#     if j<len(s2):
#         s3=s3+s2[j]
#         j=j+1
# print(s3)


# 17.	wap to display the sum of first n numbers.

# n=eval(input("Enter value of n : "))
# sm=0
# i=0
# while i<=n:
#     sm=sm+i
#     i=i+1
# print(sm)


# 18. wap to achieve given output.
# 	i/p : "one two three four five six seven"
# 	o/p : "one owt three ruof five xis seven"

# str1=eval(input("Enter words : "))
# c=0
# str2=""
# l=str1.split()
# while c<len(l):
#     if c %2==0:
#         str2 +=l[c]+" "
#     else:
#         str2+=l[c][::-1]+ " "
#     c+=1
# print(str2)


# 19.	wap to enter name, percentage and marks in a dictionary and print information on the screen.

# nm=eval(input("Enter name : "))
# p=eval(input("Enter percentage : "))
# mark=eval(input("Enter marks : "))
# d={}
# d.setdefault("name",nm)
# d.setdefault("percentage",p)
# d.setdefault("marks",mark)
# print(d)



# 20.	wap to prompt user to enter some name until they enter "Python"
# nm=eval(input("enter name : "))
# name=""
# while name!="python":
#     name=nm
# print("prompted python")


# name = ""
# while name != "python":
#     name = input()
# print("prompted python")



# 21.	wap to iterate in a list check for even numbers inside list and add them

# l = [10,20,25,30,45,60,"hii"]
# i=0
# sm=0
# while i<len(l):
#     if isinstance(l[i],int) and l[i]%2==0:
#         sm=sm+l[i]
#     i=i+1
# print(f"sum of all even number inside a list is : {sm}")


# 22.	wap to iterate inside dictionary and fetch each key separately.

# d2={1:10,2:20, 'b':"bat",3:30, "a":"apple",4:60}
# l=list(d2.keys())
# i=0
# while i<len(l):
#     print(l[i],end=" ")
#     i=i+1



# 23.	wap to iterate inside dictionary fetch all the keys. if keys are integers multiply

# d = {'a': 100, 455:200, 'b':300, 60:400}
# k=list(d.keys())
# i=0
# mult=1
# while i<len(k):
#     if isinstance(k[i],int):
#         mult=mult*k[i]
#     i=i+1
# print(f"multiplication of {k} is {mult}")


# 24. wap to iterate in a list if list elements are string type then store them in separate list

# list1 = ["hello", 10, 20.55, True, "hai", "bye"]
# l=[]
# i=0
# while i<len(list1):
#     if isinstance(list1[i],str):
#         l.append(list1[i])
#     i=i+1
# print(f"string type elements in {list1} are {l}")



# wap to iterate inside a list check if it has nested list if yes merge them.
# list1 = ["hello", 10, 20.55, True, "hai", "bye",[25,90,False,"good"]]
#
# list1 = ["hello", 10, 20.55, True, "hai", "bye",[25,90,False,"good"]]
# list2=[]
# i=0
# while i<len(list1):
#     if isinstance(list1[i],list):
#         list2.extend(list1[i])
#         list1.remove(list1[i])
#     i=i+1
# print(list1+list2)
#
#
# 26. create a list using while loop, take list elements from user.
#
# e=eval(input("Enter list elements : "))
# l=[]
# i=1
# while i<=5:
#     l.append(e)
#     i=i+1
# print(l)
#
#
# 27.  wap to print 2 tables.
# i=1
# while i<=10:
#     res=2*i
#     print(f"2 * {i} = {res}")
#     i=i+1
#
#         OR
#
# t=eval(input("Enter number : "))
# i=1
# while i<=10:
#     print(f"{t} * {i} = {t*i}")
#     i=i+1
#
#
# 28. wap to print sum of 'n' natural number.
# n=eval(input("Enter value of n : "))
# i=1
# sm=0
# while i<=n:
#     sm=sm+i
#     i=i+1
# print(f"sum of {n} natural number is : {sm}")
#
#
#
#
# 29. wp ro print 2 table in reverse order. 2 * 10 = 20, 2 * 9 = 18, ... 2 * 1 = 2
#
# i=10
# while i>=1:
#     res=2*i
#     print(f"2 * {i} = {res}")
#     i=i-1
#
#
#
# 30. wp to print name which are starts with vowels in given list
# l = ["Asha", "Sushma", "Nishma", "Oshma", "Eshma", "Kashma"]
#
# l = ["Asha", "Sushma", "Nishma", "Oshma", "Eshma", "Kashma"]
# i=0
# while i<len(l):
#     if l[i][0] in "AEIOUaeiou":
#         print(l[i],end=" ")
#     i=i+1
#
#
# 31. wp to print name only if the length of the name is even.
# l = ["Rama", "Bhema", "Shamamama", "Komaa", "Soma", "Obbama"]
#
# l = ["Rama", "Bhema", "Shamamama", "Komaa", "Soma", "Obbama"]
# i=0
# while i<len(l):
#     if len(l[i])%2==0:
#         print(l[i],end=" ")
#     i=i+1
#
#
#
# 32. wp to print the elemnts in tuple only if it is collection data type.
# l = (10, 2.5, [10, 20], True, (33, 22), {30, 10}, 2.2, 3+5j, {"a":10}, "last")
#
# l = (10, 2.5, [10, 20], True, (33, 22), {30, 10}, 2.2, 3+5j, {"a":10}, "last")
# i=0
# while i <len(l):
#     if isinstance(l[i],(str,list,tuple,set, dict)):
#         print(l[i],end=" ")
#     i=i+1

#
