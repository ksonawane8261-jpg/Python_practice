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