# print("Hello python")


# input() : built in function
#
# a=input("enter the data")
# print(type(a))

# x1=list(input("enter the data"))
# print(type(x1))

# x1=str(input("enter the data"))
# print(type(x1))
#
# x1=tuple(input("enter the data"))
# print(type(x1))
#
# x1=set(input("enter the data"))
# print(type(x1))
#
# # x1=dict(input("enter the data"))
# print(type(x1))
# dict not support

# x2=eval(input("enter the data"))
# print(type(x2))

# x2=eval(input("enter the data"))
# print(type(x2))


# isinstance():
# syntax : isinstance(value, datatype) --> output in True or False

#2. abs() : abs : absolute
#  note : if we want to convert positive to negative or vice versa

#3. max()
# in the list maximum number

#4. min()
# in the list minimum number

#5.sum() :
# some of numbers
# x=[1,2,3,4,5,7]
# print(max(x))
# print(min(x))
# print(sum(x))



#                           # IF STATEMENT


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
# if ord("0")<=ord(a)<=ord("9") :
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

# x="evening batch"
# # c1=eval(input("Enter character : "))
# c="g"
# if c in x :
#     print("its apart or given string")




#                               # PRACTICE OF IF CONDITION



# 1.wap to check the number is odd (take userinput)

# a=eval(input("Enter any number : "))
# if a%2==1:
#     print("The entered number is odd,",a)

#  2.wap to check the number is even (take user input)

# a1=eval(input("Enter any number : "))
# if a1%2==0:
#     print("The entered number is even",a1)


# 3.wap to check if the student has scored 70% print "good luck "(take user input)
# a2=eval(input("Enter students score : "))
# if a2==70:
#     print("good luck")

#  4.wap to check which number is greater using if condition a=98 b=67
# a=98
# b=67
# if a>b :
#     print(f"{a} is greater than {b}")
#
#     #OR
# if b<a:
#     print(f"{b} is lesser than {a}")
# a=98
# a3=eval(input("Enter any number : "))
# if a3>a :
#     print(f"Entered number {a3} is greater than {a}")

#  5.wap to check if the given string has even length of character s="hey guys you all are Osam"
# s="hey guys you all are Osam"
# print(len(s))
# if len(s)%2==0:
#     print("The given string is even length")
#
#     # or
# if len(s)%2==1:
#     print("The entered string is odd length")


#  6.wap to check if the given number is divisible by 5 (take user input)
# b=eval(input("Enter any number : "))
# if b%5==0:
#     print("Entered number is divisible by 5")

#  7.wap to check if the given programming is present in the list p=["java","python","c","c++","RUBy","golang"]
# p=["java","python","c","c++","RUBy","golang"]
# p1= eval(input("Enter any programming language name : "))
# if p1 in p :
#     print(F"{p1} is present in a p : {p}")

#  8.wap to check eligible to vote take user input as a age
# age=eval(input("Enter the age : "))
# if age>18 :
#     print("Eligible for vote")


#  9.wap to check if the given number is positive take user input
# n=eval(input("Enter any number : "))
# if n>=0:
#     print(f"entered number {n} is positive number")


# 10.wap to check if the given string is palindrome (take user input)
# p2=eval(input("Enter the string : "))
# if p2==p2[::-1]:
#     print(f"Entered string {p2} is a palindrom")


#  11.wap to check if the first letter in the given string is consonant s="Lahari is a good student"
# s= "Lahari is a good student"
# print(s[0])
# if s[0]!="aeiou" :
#     print(f"The entered string starting with consonant {s[0]}")

    # or


# q=eval(input("Enter any string : "))                                 # ----------------> ERROR
# if q[0] != "AEIOUaeiou":
#     print(f"The first letter of given string {q} is consonant")


#  12.wap to check the given string is uppercase or not (take user input)
# s1=eval(input("Enter any string : "))
# if s1.isupper():
#     print("The entered string is uppercase")


#  13.wap to check the given value is string (take user input)
# s2=eval(input("Enter any string : "))
# if type(s2)==str :
#     print("Its a string value")
#
#     # OR
# if isinstance(s2,str):
#     print("Its a string value")


# 14.wap to display "Python Coding" if the number is greater than 1 and less than 5 (take user input)
# n1=eval(input("Enter any number : "))
# if n1>1 and n1<5:
#     print("Python Coding")


#  15.wap to check whether given number is negative and print "its negative guys"
# n2=eval(input("Enter any number : "))
# if n2<0:
#     print("Its negative guys")


#  16.wap to check whether given input is divisible by 2 and 6 if condition is True ,convert the given number to complex number.(take user input)
# n3=eval(input("Enter any number : "))
# if n3%2==0 and n3%6==0:
#     print("The complex form of entered number is: ",complex(n3))

#  17.wap to check whether the given number is even or not,if even store the value inside the list (take user input)
# n4=eval(input("Enter any number : "))
# l=[]
# if n4%2==0:
#     l.append(n4)
#     print(l)
#
#     # OR
#
# d=60
# l1=[]
# if d%2==0:
#     l1.append(d)
#     print(l1)

#             # without using inbuilt function
# d1=eval(input("Enter any number : "))
# l2=[]
# if d1%2==0:
#     l2=l2+[d1]
#     print(l2)

#  19.wap to check whether a given value is divisible by 5 and 7,if the value is divisible then display the square of the values (take user input)
# z=eval(input("Enter any number : "))
# if z%5==0 and z%7==0:
#     print(f"The squre of {z} is :",z**2)


#  20.wap to check whether a given value is present in between 45 and 200 and the number should be divisible by 4 and 5 ,if satisfied,display the ascii characters (take user input)
# x=eval(input("Enter any number : "))
# if x>=45 and x<=200 and x%4==0 and x%5==0: # 45<=x<=200
#     print(f"The ASCII value of {x} is: ",chr(x))


#  21.wap to checking if a string contains a substring string="hello world" sub_string="world"
# s="hello world"
# s1="world"
#
# if s1 in s :
#     print(f"{s1} is a substring of {s}")


    # OR
# q="Python programming language"
# q1=eval(input("Enter any string : "))
# if q1 in q:
#     print(f"Entered string {q1} is a substring of given string :{q}")



#  22.wap to check whether a character is in the alphabet or not,if it is alphabet,store the value inside a dict(key as a character and  value as a ascii value)
# c=eval(input("Enter any character : "))
# if c.isalpha():
#     print({c:ord(c)})
   # OR
# y=eval(input("Enter any character : "))
# d={}
# if y.isalpha() :
#     d[y]=ord(y)
#     print(d)

#  23.wap to check whether a character is in uppercase or not,if uppercase,convert to lowercase and store the value inside the dictionary (character as key and ascii as value) take user input
# d=eval(input("Enter any character : "))
# if d.isupper():
#     print(d.lower())
#     print({d.lower():ord(d)})

       #OR
# d1=eval(input("Enter any character : "))
# d2={}
# if d1.isupper():
#     x=d1.lower()
#     d2[x]=ord(x)
#     print((d2))


#                    # IF ELSE STATMENT


# if condition :
#     statement1
#     stsetment2    ----> true state block
# else :
#     statement1
#     statement2    ----> false state block
from asyncio import Event

# wap to check the given number is even as it is else make negative number

# n=eval(input("Entyer any number : "))
# if n%2==0:
#     print(f"The  given number{n} is even")
# else :
#     print(-abs(n))


# wap to check the in the given string first character is uppercase or not if it is not capitalize it
# s=eval(input("Enter any string: "))
# if s[0].isupper():
#     print("character in uppercase")
#
# else:
#     print(s.capitalize())



# wap to check the given number is odd make it even take user input
# a=eval(input("Enter any number : "))
# if a%2==1 :
#     print(f"Entered number {a} is odd")
# else :
#     a=a+1
#     print("Its a even number")

#1. wap to check the given number is even or odd
# n=eval(input("Enter any number : "))
# if n%2==0:
#     print(f"The entered number {n} is even")
# else:
#     print(f"The entered number {n} is odd")


#2. wap to  whether the male and female are eligible for wedding
# a1=eval(input("Enter female age : "))
# a2=eval(input("Enter male age : "))
# if a1>=21 and a2>=25 :
#     print("Both are eligible for wedding")
# else:
#     print("Not eligible for wedding")

#5. wap to find greater value among the two numbers n1=34 n2=54

# n1=34
# n2=54
# if n1>n2 :
#     print(f"the {n1} is greater than {n2}")
# else:
#     print(f"the {n2} greater than {n1}")


#6. wap to check if the given number is even or not, if it is not even add+1 and make it even (user input)
# q=eval(input("Enter the number : "))
# if q%2==0:
#     print(f"Entered number {q} is even")
# else:
#     print("Even of entered number is:",q+1)


#8.wap to check if the given number is even, if it is even reduce it to half else make exponant
# w=eval(input("Enter the number: "))
# if w%2==0:
#     print(w/2)
#
# else:
#     print(f"exponant of {w} : ",w**2)



# 9. wap to check number should be divisible by 3 and 7
# e=eval(input("Enter any number : "))
# if e%3==0 and e%7==0:
#     print(f"Enterd number {e} is divisible by 3 and 7")
# else:
#     print(f"Entered number not divisible by 3 and 7")



#10. wap if length of string is even then reverse else convert into uppercase
# s=eval(input("Enter any string : "))
# if len(s)%2==0:
#     print(f"reverse of {s} :", s[::-1])
# else:
#     print(s.upper())


#11. wap to check number is positive or negative
# r=eval(input("Enter any number : "))
# if r>=0 :
#     print(f"The entered number {r} is positive")
# else:
#     print(f"The entered number {r} is negative")


#12. wap to check data is individual data type or not
# d=eval(input("Enter any data type name : "))
# if isinstance(d,(int,float,complex,bool)):
#     print(f"The enter data type {d} is individual data type")
# else:
#     print(f"Entered data type is not individual data type")


#14. wap to check length of dictionary and length  of dictionary is even print as it is or else add item and make it even
# D={"a":"apple","b":"ball","c":"cat"}
# if len(D)%2==0:
#     print("dictionary : ",D)
# else :
#     #D["d"]="dog" # or
#     D.update({"d":"dog"})
#     print("Even length dictionary is: ",D)



#15. wap to check the given number is greater than 5 if it is greater convert that number into negative number else print number as it is
# d1=eval(input("Enter any number : "))
# if d1>5:
#     print(f"The negative of entered number {d1} is :",-abs(d1))
# else:
#     print(f"Entered number : {d1}")


#16. wap to check the given number is smaller than 10 if it os smaller find the exponant of it else print the number as it is
# num=eval(input("Enter any number : "))
# if num<10:
#     print(f"The exponant of {num} is : ",num**2)
# else:
#     print("The enterd number is : ",num)


#17. wap to check the given number is odd if it is odd divid it by 2 and print reminder and quotient else print it is even
# x=eval(input("Enter any number : "))             # ----------------> # not solved
# if x%2==1:
#     y=divmod(x,2)
#     print(f"Reminder and quotient: ",(y))
# else:
#     print(f"The entered number {x} is even")

    # OR
# a=eval(input("Enter any number : "))
# if a%2==1:
#     x=divmod(a,2)
#     print(x)
# else:
#     print(a)


#18. wap to check if the given character is alphabet or not, create a replica of it for 2 times.(take user input)
# s=eval(input("Enter any character : "))
# if s.isalpha():
#     print(f"replica of entered character {s} is : ",s*2)


#19.wap to check if wheter the given number value is divisible by 6 or not, if it is divisible cube that number or else perform left shift operation by 3
# a=eval(input("Enter any number : "))
# if a%6==0:
#     print(f"The cube of enterd number {a} is : ",a**3)
# else:
#     print(f"left shift of {a} by 3 is : ",a>>3)


# leap or not

# q=eval(input("Enter any year : "))
# if q%4==0:
#     print("Its a leap year")
# else:
#     print("Its not a leap year")


#                       # ELIF CONDITION PROGRAMS


# else if : wheneve we have multiple conditions that we use else if
# syntax :


    # if condition :
    #         statment
    #     elif condition:
    #         statment
    #     elif condition:

    #         statement
    # else:
    #     statement

# wap to check givennumber is positive or negative or neutral
# n=eval(input("Enter any number : "))
# if n>0:
#     print("Its a positive number")
# elif n==0:
#     print("Its a neutral number")
# else:
#     print("its a negative number")


# wap to check the given character is uppercase or lowercase or digit or special character
# x=eval(input("Enter any character : "))
# if x.isupper():
#     print("Its a uppercase character")
# elif x.islower():
#     print("Its a lowercase character")
# elif x.isdigit():
#     print("Its a digit or number")
# else:
#     print("Its a special character")

          # without inbuilt function

# x=eval(input("Enter any character : "))
# if ord("A")<=ord(x)<=ord("Z"):
#     print("Its uppercase")
# elif ord("a")<=ord(x)<=ord("z"):
#     print("Its a lowercase character")
# elif ord("0")<=ord(x)<=ord("9"):
#     print("Its a digit")
# else:
#     print("Its a special character")



# wap to check the given data type is single value data type or sequence or collection

# data=eval(input("Enter any data type name : "))
# if isinstance(data,(int,float,complex,bool)):
#     print("Its a single value datatype")
# elif isinstance(data,(str,list,tuple)):
#     print("Its a sequence")
# else:
#     print("Its a collection data type")

# wap if input is string return its length else if input is list pop an element esle if input is tuple reverse else invalid input
# s=eval(input("Enter any string : "))
# if isinstance(s,str):
#     print("length of string is : ",len(s))
# elif isinstance(s,list):
#     print(s.pop())
# elif isinstance(s,tuple):
#     print(s[::-1])
# else:
#     print("Invalide input")


# wap to take markes of five subjects and calculate the avrage , if the avreag is between 90 to 100 print distingtion , if 75 to 89 print 1st class
# if it is 60 to 74 print 2 nd class if 50 to 59 print 3rd class and below  50 is failed(total marks=100)
# s1=eval(input("Enter marks of 1st subject : "))
# s2=eval(input("Enter marks of 2nd subject : "))
# s3=eval(input("Enter marks of 3rd subject : "))
# s4=eval(input("Enter marks of 4th subject : "))
# s5=eval(input("Enter marks of 5th subject : "))
# s=(s1+s2+s3+s4+s5)/5
# print("Average mark of all subject is : ",s)
#
# if 90<=s<=100:
#     print("Distinction")
# elif 75<=s<=89:
#     print("First Class")
# elif 60<=s<=74:
#     print("Second Class")
# elif 50<=s<=59:
#     print("Third Class")
# else:
#     print("Failed")



# wap to check whitch number is greater number among three numbers a=35 b=78 c=88
# a=35
# b=78
# c=88
# if a>b and a>c :
#     print(f"a={a} is greater")
# elif b>a and b>c:
#     print(f"b={b} is greater")
# else:
#     print(f"c={c} is greater")

            # for smaller number

# if a<b and a<c:
#     print(f"{a} is smaller")
# elif b<a and b<c:
#     print(f"{b} is smaller")
# else:
#     print(f"{c} is smaller")


           # taking user input

# n1=eval(input("Enter 1st number : "))
# n2=eval(input("Enter 2nd number : "))
# n3=eval(input("Enter 3rd number : "))
# if n1>n2 and n1>n3:
#     print(f"n1={n1} is greater")
# elif n2>n1 and n2>n3:
#     print(f"n2={n2} is greater")
# else:
#     print(f"n3={n3} is greater34")


#4. wap to check age  belong to to categ, 31 to 60 ur men, y 0=17 child and 18 to 30 ur adult 61 to 100 senioro citizen else invalid

# a=eval(input("Enter age : "))
#
# if 0<=a<=17:
#     print("child")
# elif 18<=a<=30:
#     print("Adult")
# elif 31<=a<=60:
#     print("Men")
# elif 61<=a<=100:
#     print("Senior Citizen")
# else:
#     print("Invalid Input")

#5. wap to give hike to an employee based on his expeience u shold ask employee date of joining , exp 0to 2 years no hike and 3 to 5 years 5000rs hike and
# 6 to 8years 7000rs and 9 to n years 10000rs
#
# doj=eval(input("Enter date of joing : "))
# exp=2024-doj
# print("The expriance of employee: ",exp)
# if 0<=exp<=2:
#     print("no hike")
# elif 3<=exp<=5:
#     print("hike: 5000rs")
# elif 6<=exp<=8:
#     print("hike : 7000rs")
# else:
#     print("hike:10000")


#10. wap to give idcount to customer based on total price(p1+p2+p3) 1000 to 3000 , price 500 discount and 3001 to 5000 price 1000,
# discount more than 5001 price 1200 discount and less than 1000 price no discount
# p1=eval(input("Enter price p1 : "))
# p2=eval(input("Enter price p2 : "))
# p3=eval(input("Enter price p3: "))
#
# ttl = (p1+p2+p3)
# print("Total of all prices : ",ttl)
#
# if 1000<=ttl<=3000:
#     print(" 500 discount ")
# elif 3001<=ttl<=5000:
#     print(" 1000 discount")
# elif ttl>5001:
#     print("1200 discount")
# else:
#     print("No discount")


#8. wap to check the  height of the student and make them in stand in order

# h=eval(input("Enter hight : "))
# if 1<=h<=5:
#     print("stands first")
# elif 6<=h<=10:
#     print("Stands second")
# elif 11<=h<=15:
#     print("Stands third")
# elif 16<=h<=20:
#     print("Stands fourth")
# elif 21<=h<=25:
#     print("Stands fifth")
# else:
#     print("Stands last")


#11. wap to check if the given number is even or odd or zero
# n=eval(input("Enter any number : "))
# if n%2==0:
#     print(f" The number {n} is even")
# elif n==0:
#     print(f"The number {n} is zero")
# else:
#     print(f"The number {n} is odd")

#9. wap to check eligiblity for marrige

# m=eval(input("Enter age of male : "))
# f=eval(input("Enter age of female : "))
#
# if 18<=m<=20 and 15<=f<=18:
#     print("Its a child marrige")
# elif 21<=m<=24 and 19<=f<=21:
#     print("Its a love marrige")
# else:
#     print("Its a arrange marrige")


# wap to check given number is divisible by 7 and 5
# n=eval(input("Enter any number: "))
#
# if n%7==0 :
#     print("The {n} is divisible by 7")
#     if n%5==0:
#         print("The {n} is divisible by 5")
#     else:
#         print("the {n} is not divisible by 5")
# else:
#     print("The {n} not divisible by 7")



#                       # NESTED IF ELSE PROGRAMS


# wap to check given number is divisible by 7 and 5
# n=eval(input("Enter any number: "))
#
# if n%7==0 :
#     print("The {n} is divisible by 7")
#     if n%5==0:
#         print("The {n} is divisible by 5")
#     else:
#         print("The {n} is not divisible by 5")
# else:
#     print("The {n} not divisible by 7"), invalid data type
from traceback import print_tb

from unicodedata import numeric

# wap to perform list operation  user should  enter only list data type
# if operation 1 pop() if option2 sort() if option 3 clear invalid option
# l=eval(input("Enter data : "))
# if isinstance(l,list):
#     options=eval(input("Enter the options (1,2,3)"))
#     if options==1:
#         print(l.pop())
#         print(l)
#     elif options==2:
#         l.sort()
#         print(l)
#     elif options==3:
#         l.clear()
#         print(l)
#     else:
#         print("Invalid input")
# else:
#     print("Invalid datatype")


# wap to book ticket in book my show
# condition : first it should ask theater name then it should display the movie availables
# then it has to display ticket price and in the end ticket should be booked

# theaters=["PVR","cinipole","imax","ctpried"]
# user=eval(input("Enter the theater name : "))
# if user in theaters :
#     print(f"The user selected the theaters {user}")
#     movies=["aniaml","stree2","RRR","KGF"]
#     user1=eval(input("Enter the movie name : "))
#     if user1 in movies:
#         print(f"User is selected the theater{user} and {user1} selected the moive")
#         prize=[250,350,450,400]
#         amount = eval(input("Enter the amount : "))
#         if amount ==prize[0]:
#             print(f"User is selected the theater{user} and {user1} selected the moive and price is {amount}")
#         if amount==prize[1]:
#             print(f"User is selected the theater{user} and {user1} selected the moive and price is {amount}")
#         if amount==prize[2]:
#             print(f"User is selected the theater{user} and {user1} selected the moive and price is {amount}")
#         if amount==prize[3]:
#             print(f"User is selected the theater{user} and {user1} selected the moive and price is {amount}")
#         else:
#             print("No tockit")
#     print("Wrong movie selected")
# else:
#     print("Wrong theater selected")



# wap to give 10% off only who is purchasing in credit card and min 3 product should purchase and each product price should be more than 500
# mode=eval(input("Enter mode of payment : "))
# if mode=="credit card":
#     products=eval(input("Enter the product : "))
#     if products>=3:
#         products1=eval(input("Enter the price : "))
#         products2 = eval(input("Enter the price : "))
#         products3 = eval(input("Enter the price : "))
#
#         if products1>=500 and products2>=500 and products3>=500:
#             total=(products1+products2+products3)
#             price=total-(total*0.1)
#             print(f"total amount is {total} and discount id {price}")
#         else:
#             print("Product price is less than 500")
#     else:
#         print("products less than 3")
# else:
#     print("cash on delivery")


# wap to validate facebook username and password condition is : username:"python" and password:"python masters

# us=eval(input("Enter username : "))
# if us=="python":
#     print(f"username is {us} . Its a valid username")
#     ps=eval(input("Enter password : "))
#     if ps=="python masters":
#         print(f"password is{ps}.Its a valid password")
#     else:
#         print("Its a invalid password")
# else:
#     print("Its a Invalid Username")


#wap to purchase a phone from the shopping app
# apps=["flipcart","Amazon"]
# categories=["Electronics","Mobile","Fashion","Furniture"]

# apps=["flipcart","Amazon"]
# a=eval(input("Enter app name from where you want to purchase a mobile : "))
# if a in apps:
#     print(f"user selected the app {a} ")
#     categories=["Electronics","Mobile","Fashion","Furniture"]
#     m=eval(input("Enter product name : "))
#     if m==categories[0]:
#         print("You have enterd electronic product")
#     elif m==categories[1]:
#         print("You have entered mobile product")
#     elif m==categories[2]:
#         print("You have entered Fashion product")
#     elif m==categories[3]:
#         print("You have entered furniture product")
#     else:
#         print("Enterd Invalid Input")
# else:
#     print("User selected Invalid Input")



# ASSIGNMENT

#1. wap to check whether the given number is odd. if odd store the given number in tuple

# n=eval(input("enter any number : "))
# t=()
# if n%2==1:
#     t=t+(n,)
#     print(t)
# else:
#     print(f"Enterd  number {n} is even")

    # print(f"The entered number {n} is odd")
    # n2=str(n) #------- typecasting
    # # print(type(n2))
    # n2.apend(n2)



#2. wap to check whether a given values last digit is greater than 5 or not if greater perform the bitwise right shift operator
# a=eval(input("enter any number : "))
# if a%10>5:
#     print(f"The last digit of {a} is greater than 5")
#     print(a>>2)
# else:
#     print(input("less than 5"))



# 3. wap to check whether a given number is an integer and an odd number if the condition satisfied, the integer is divisible by 5 and
# display the result

# q=eval(input("Enter any number : "))
# if isinstance(q,int) and q%2==1:
#     print("Condition satisfied")
#     if q%5==0:
#         print("q is divisible by 5")
#     else:
#         print("not divisible by 5")
# else:
#     print("Condition not satisfied")


#4. wap to check whether the give value is an integer or not, if integer the given value is converted into string and display the result

# s=eval(input("Enter any value : "))
# if isinstance(s,int):
#     s1=str(s)
#     print(f"integer into string form : ",s1)
#     print(type(s1))


# 5. wap to check whether the given two integers are equal or not , if both are equal, perform addition and display the result
# i1=eval(input("Enter first number : "))
# i2=eval(input("Enter second number : "))
# if i1==i2:
#     print(f"addition of {i1} + {i2} = ",(i1+i2))
# else:
#     print("Entered numbers are not equal")



#6. wap to check whether a character is in the lowercase or not, if the lowercase, perform the replication operation on that characters
# s=eval(input("Enter any character : "))
# if s.islower():
#     s1=s*2
#     print(f"Replication of {s} is ",s1)
# else:
#     print(f"Enterd character {s} is not lowercase")


#7. wap to check whether a given character is vowel or not if it is vowel print next character else print previous character
# c=eval(input("enter any character : "))
# if c in "aeiouAEIOU":
#     c1=ord(c)+1
#     print(F"Next character of {c} is ",chr(c1))
# else:
#     c1=ord(c)-1
#     print(f"Previous character of {c} ",chr(c1))


# 8. wap to check to the given number is even then convert negative else print as it
# e=eval(input("Enter any number : "))
# if e%2==0:
#     print(f"Enter number {e} is even")
#     print(-abs(e))
# else:
#     print(f"enterd number is {e}")


# 9. wap to turn fan ON or OFF (condition 1 : fan ON   o: fan OFF)
# condition=[0,1]
# a=eval(input("Enter condition o or 1 : "))
# if a in condition:
#     if a==0:
#         print("FAN ON")
#     else:print("FAN OFF")
# else:
#     print("Invalid Input")


#10. wap to accept percentage from the user and display the grade according to the following criteria
# marks > 90: grade A , >80 and<=90 :B, >=60 and <=80 : C, below 60 : D
# m=eval(input("Enter percentage : "))
# if m>90:
#     print("Grade : A")
# elif 80<m<=90:
#     print("Grade : B")
# elif 60<=m<=80:
#     print("Grade : C")
# else:
#     print("Grade : D")


#11. Accept 3 sides triangle and check either the triangle possible or not(take user input)
# triangle is possible only when sum of any sides is greater than 3rd side
# s1=eval(input("Enter 1st side of triangle : "))
# s2=eval(input("Enter 2nd side of triangle : "))
# s3=eval(input("Enter 3rd side of triangle : "))
# if (s1+s2)>s3:
#     print("Its a triangle")
# else:
#     print("Its not a traingle")


#12. wap check the given number is digit or not try it both with and without using built in function (take user input)
# n=eval(input("Enter any number : "))
# if n.isdigit():
#     print(f"The number {n} is digit")
# else:
#     print(f"the number {n} is not a digit")

#             # without built in function

# n=eval(input("Enter any number : "))
# if ord("0")<=ord(n)<=ord("9"):
#     print(f"The number {n} is digit")
# else:
#     print(f"The number {n} is not digit")


#14. wap to check whether the given number lies between 1 to 19 , if it is true square that number
# or else false cube that number and display the number
# a=eval(input("Enter any number : "))
# if 1<=a<=19:
#     print(f"The number {a} lies between 0 to 19")
#     a1=(a**2)
#     print(f"The square of {a} is : ",a1)
# else:
#     a1=(a**3)
#     print(f"The cube of {a} is : ",a1)


# 13. wap to check first digit of given number is even or odd num=578
# num = 578
# num=eval(input("Enter any number : "))
# if num%10==0:
#     print(f"First digit of {num} is even")
# else:
#     print(f"First digit of {num} is odd")


# 15. wap to check whether the student has passes or failed. if the student got more than 40 marks, print PASS along with those marks,
# if it is not printed FAIL along with those marks
# mark=eval(input("Enter marks : "))
# if mark>40:
#     print(f"PASS with {mark} marks")
# else:
#     print(f"FAIL with {mark} marks")


#16. wap to check whether a given string of the fisrt character is the alphabet or not,if the alphabet prints, reverse the string
# or else print the middle character
# s=eval(input("Enter any string : "))
# if s[0].isalpha():
#     print(f"Reverse of {s} : ",s[::-1])
# else:
#     mid=int(len(s)/2)                                 # Error : middle character found
#     print("Middle character of {s}: ",mid)


#17. wap to check whether the string is less than 3 characters to print the entire string
# otherwise to print after third positions to the remaining string
# c=eval(input("Enter any string : "))
# if len(c)<3:
#     print("The string is : ",c)
# else:
#     print("entered string from 3rd position : ",c[2::])


#18. Ravi would like to buy a red pen. the cost of the pen should be 10rs, if the pen is available in shop he will
# buy the pen. If it is not there he will come out of the shop
# pen=["black pen","red pen","blue pen"]
# r=eval(input("Enter which color pen you want to buy : "))
# if r=="red pen":
#     print("ravi wants red pen and it is available")                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 ailable")
#     cost=eval(input("Enter price of pen : "))
#     if cost==10:
#         print("ravi will by a red pen")
#     else:
#         print("Ravi will come out the shop")
# else:
#     print(f"ravi wants red pen : Invalid input")


#19: wap to check if the length of both string collections are equal or not, if both are equal print the concatination the two
# strings and display or else if any one of the collection not equal print both the collections with lengths
# s1=eval(input("Enter 1st string : "))
# s2=eval(input("Enter 2nd string : "))
# if len(s1)==len(s2):
#     c=s1+s2
#     print(f"Concatination of {s1} and {s2} : ",c)
# else:
#     print(f"{s1}:",len(s1))
#     print(f"{s2}:", len(s2))




# 20. wap to check whether  a given  year is a leap year or not. if leap year  print leap year or else not a leap year
# y=eval(input("enter any year : "))
# if y%4==0:
#     print(f"{y} is a leap year")
# else:
#     print(f"{y} is not a leap year")


#21. wap to accept two integers and check whether they are equal or not if equal multiple that value or quotation value display
# n1=eval(input("Enter 1st integer : "))
# n2=eval(input("Enter 2nd integer : "))
# if n1==n2:
#     print(f"multiplication of {n1} and {n2} :",(n1*n2))
# else:
#     print(f"The quotient of {n1} and {n2} : ",(n1/n2))


#
# a=278
#
# if int(str(a)[0])%2==1:
#     print("its odd")
#
# else:
#     print("its even")


#wap to check whether a given string of the fisrt character is the alphabet or not,if the alphabet prints, reverse the string
# or else print the middle character

# a=eval(input("enter the characters"))
#
# if a.isalpha():
#     print(a[::-1])
#
# else:
#     print(a[len(a)/2])


'''
s=[3,4,6,7,9,1,5,8,9]

if len(s)%2==0:
    print("even length")

else:
    res=s[len(s)//2]
    print(res)
'''
























# for loop


# wap to print all characters in the given collection data type

# # string data type
#
# s="programming"
# for i in s:
#     print(i,end=" ")
#
# print()
#
# # list data type
# l=["hii",3,5,6,1]
# for i in l:
#     print(i,end=" ")
#
# print()
#
# #tuple data type
#
# t=("l",3,8,6,4,"good")
# for i in t:
#     print(i,end=" ")
#
# print()
#
# # set data type
#
# st={1,2,3,4,7}
# for i in st:
#     print(i,end=" ")
#
# print()
#
# # dict data type
#
# d={1:2, 4:5, 7:8}
# for i in d:
#     print(i,end=" ")
#
# print()
#
# d={1:2, 4:5, 7:8}
# for i in d.values():
#     print(i,end=" ")
#
# print()
# d={1:2, 4:5, 7:8}
# for i in d.items():
#     print(i,end=" ")

# print()
#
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
#
# for i in s:
#     if isinstance(i,(str,tuple,list,dict,set)):
#         print(i,end=" ")
#
# print()
# # # for individual
#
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

from itertools import count
from math import factorial
from os.path import split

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

# 2.wap to extract vowels and digits in a string s="hello123"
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

# 14.wap to using this list get the below output
# l = ['sun flower', 'Lilly flower', 'Marigold flower', 'lion animal', 'tiger animal', 'eagle bird', 'snake animal','lotus flower', 'pigeon bird']
# o / p: -->{'flower': ['sun', 'Lilly', 'Marigold', 'lotus'], 'animal': ['lion', 'tiger', 'snake'],'bird': ['eagle', 'pigeon']}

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