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


