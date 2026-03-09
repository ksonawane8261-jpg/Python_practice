#
# s=16
# if s%2==0 :
#     print("The given number is even",s)
#
# a=int(input("Enter the number: "))
# if a%2==0 :
#     print("The given number is even",a)
#
# # for odd
#
# b=eval(input("Enter the number : "))
# if b%2==1:
#     print("The given number is odd",b)
#
# c=int(input("Enter the number: "))
# if c%2==1:
#     print("The given number is odd")
#
# """
# type() :----> in the form of object
#
# isinstance(var_name,data type) : --> boolean formayt : ---> True/False
# """
#
# # wap to check the given character is string or not
#
# # s="active"
#
# print(type(s))
# print(isinstance(s,str))
# if type(s)==str:
#     print("its a string data type")
#
#     #or
#
# if isinstance(s,str):
#     print("Its a string data type")
#
# #note : TRUE==tRUE---> tRUE : CONDITION IS WORKING
#
# a=eval(input("Enter the value : "))
#
# if type(a)==list:
#     print("its a list data type")
#
#     # or
#
# if isinstance(a,list):
#     print("Its a list data type")
#
# a=eval(input("Enter the value : "))
#
# if type(a)==tuple:
#     print("its a tuple data type")
#
#     # or
#
# if isinstance(a,tuple):
#     print("Its a tuple data type")
#
# a=eval(input("Enter the value : "))
#
# if type(a)==set:
#     print("its a set data type")
#
#     # or
#
# if isinstance(a,set):
#     print("Its a set data type")
#
# #wap to check to check the given character is uppercase
#
# a="HELLO"
#
# if a.isupper():
#     print("The given character is uppercase",a)
#
#     # or
# a1=eval(input("Enter the string : "))
# if a1.isupper():
#     print("The given scharacter is uppercase",a1)
#
# wap to check the given character is even length means reverse it,  take user input
#
# a=eval(input("Enter the character : "))
# print(len(a))
#
# if len(a)%2==0 :
#     print(a[::-1])

    #or

# a1=input("Enter the character : ")
#
# if len(a1)%2==0 :
#     print(a1[::-1])

#
# # wap to check in the given string 1 chacater is vowel convert to uppercase
#
# a="india"
#
# # hint --> var_name.[position]
# # print(a[0])
#
# if a[0] in "aeiou" :
#     print(a.upper())
#
# # wap to ending
#
# a="active"
# if a[-1] in "aeiou" :
#     print(a.upper())
#
# # wap to check the given bike is present in a list or not
#
# x=["TVS","R45","BMW","T20","FZ"]
# y=eval(input("enter the bike name : "))
# if y in x :
#     print("the given bike name present in a list",y)
#
#     # wap to check the given number is divisible by 5
#
# a=eval(input("Enter the number : "))
# if a%5==0 :
#     print("The given number is divisible by 5",a)
#
# #wap to check the given character is palindrom
#
# a=eval(input("Enter the character : "))
#
# if a==a[::-1]:
#     print("its a palindrom")

# 17.wap to check whether the given number is even or not,if even store the value inside the list (take user input)

# n2=eval(input("Enter any number : ")) # ---> ERROR solved
# if n2%2==0 :
#     print("The entered number is even")
#     n3=list([n2])
#     print(n3)

# a=10
# l=[]
# if a%2==0 :
#     l.append(a)
#
# b=20
# k=[]
# if b%2==0:
#     k=k+b       # TypeError : can concatinate only list (not int) to list
#     print(k)
#
# b=20
# k=[]
# if b%2==0 :
#     k+=[b]
#     print(k) #

#wap to check the given numbe is digit or not
# a='7'
# # if a.isdigit():
# #      print("its digit")
#
#      # using inbuilt
# if ord("0") <= ord("9") :
#     print("its a digit")
#
#     # or
# if 48<=ord(a)<=57 :
#     print("its a digit")
#
#    # or
#
# if 48<=55<=57:
#     print("its a digit")

# wap to check given character is uppercae convert to into lower case

#with using inbuilt function
#s=eval(input("Enter the character : "))

# if s.isupper() :
#     print(s.lower())

    # without inbuilt function

# range of A to Z ------------------->65 to 90
# range of a to z ------------------->97 to 122
# range of 0 to 9 ------------------->48 to 57

# if ord("A")<=ord(s)<=ord("Z"):
#     print(chr(ord(s)+32))

    # or
# q="H"
# if 65<=72<=90:
#     print(chr((72)+32))   # if upper to lower --> add 32
#
# # a----z : 97 to 122
#
# q1="h"
# if 97<=104<=122 :
#     print(chr((104)-32))   # if lower to upper --> minus 32


# wap to check given number is odd means convert to complex number

# n1=eval(input("Enter any number : "))
#
# if n1%2==1 :
#     print(complex(n1))
#
#
# # wap to check the given string is lower convert first character only upper case
#
# s1 = eval(input("Enter the string : "))
# if s1.islower():
#     print(s1.capitalize())

# wap to check the given number is even then convert it intoi negative -->-abs(input)

# n2=eval(input("Enter any number : "))
#
# if n2%2==0 :
#     print(-abs(n2))

#wap to check given character is present in the string or not
"""
x="evening batch"
# c1=eval(input("Enter character : "))
c="g"
if c in x :
    print("its apart or given string")
"""
