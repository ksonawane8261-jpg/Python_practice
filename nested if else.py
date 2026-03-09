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
#             print("No ticket")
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
#     print(chr(c1))
# else:
#     c1=ord(c)-1
#     print(chr(c1))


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


#14. wap to check whether the given number lies between 1 to 19 , if it is true square that umber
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
#     print("ravi wants red pen and it is available")
#     cost=eval(input("Enter price of pen : "))
#     if cost==10:
#         print("ravi will by the red pen")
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
#     print(f"The quotent of {n1} and {n2} : ",(n1/n2))

