# 3.wap to check if the student has scored 70% print "good luck "(take user input)

# score=eval(input("Enter the student percentage : "))
#
# if score==70 :
#     print(f"The student get {score} score, GOOD LUCK ")

# 4.wap to check which number is greater using if condition a=98 b=67
# a=98
# b=67
# if a>b :
#     print("a is greater than b ")
#
#     # or
# if a<b :
#     print("a is less than b ")

#5.wap to check if the given string has even length of character s="hey guys you all are Osam"
#
# s="hey guys you all are Osam "
# print(len(s))
#
# if len(s)%2==0 :
#     print("The given string has even length of characters ",s)

# 6.wap to check if the given number is divisible by 5 (take user input)

# n=eval(input("Enter any number : "))

# if n%5==0 :
#     print("The entered number is divisible by 5 ", n)

#  7.wap to check if the given programming is present in the list p=["java","python","c","c++","RUBy","golang"]

# p=["java","python","c","c++","RUBy","golang"]
# p1=eval(input("Enter the programming name : "))
# if p1 in p :
#     print("The enterd programming name is present in a given list :",p1)

# 8.wap to check eligible to vote take user input as a age

# age =eval(input("Enter the age : "))
# if age>=18 :
#     print("Eligible for vote")

#9.wap to check if the given number is positive take user input

# n1=eval(input("Enter any number : "))
#
# if n1>=0:
#     print("The entred number is positive")

# 10.wap to check if the given string is palindrome (take user input)

# p1=eval(input("Enter any string : "))
# if p1==p1[::-1] :
#     print("The entered number is palindrom : ",p1)

# 11.wap to check if the first letter in the given string is consonant s="Lahari is a good student"

# s="Lahari is a good student"
# print(s[0])
#
# if s[0] not in "aeiouAeiou" :
#     print("The given string is consonant")

    # or by user input

# s1=eval(input("Enter any string : ")) #-----> #  ERROR
# print(s1[0])
# if s1[0] not in"aeiouAEIOU" :
#     print("First letter of entered string is consonant,",s1)
# else:
#     print("its a vowel")

#  12.wap to check the given string is uppercase or not (take user input)

# a2=eval(input("Enter the string : "))
#
# if a2.isupper() :
#    print("The entered string is uppercase : ",a2)

#  13.wap to check the given value is string (take user input)

# s=eval(input("Entered any value : "))
# if type(s)==str:
#     print("The entered value is string, ",s)
#
#     # or
# if isinstance(s,str):
#     print("The entered value is string, ",s)

#  14.wap to display "Python Coding" if the number is greater than 1 and less than 5 (take user input)

# a=eval(input("Enter any number : "))
# if a>1 and a<5 :
#     print("Python coding")

# 15.wap to check whether given number is negative and print "its negative guys"

# n1=eval(input("Enter any number : "))
# if n1<0 :
#     print("Its a negative number,",n1)

# 16.wap to check whether given input is divisible by 2 and 6 if condition is True,convert the given number to complex number.(take user input)

# d = eval(input("Enter any number : "))
# if d%2==0 and d%6==0 :
#     print("The complex type of entered number : ", complex(d))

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

# or right way to solve this question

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

# 19.wap to check whether a given value is divisible by 5 and 7,if the value is divisible then display the square of the values (take user input)

# n=eval(input("Enter any number : "))
# if n%5==0 and n%7==0 :
#     print("Square root of entered number is :",n**2)

# 20.wap to check whether a given value is present in between 45 and 200 and the number should be divisible by 4 and 5 ,if satisfied,display the ascii characters (take user input)

# n=eval(input("Enter the number : "))
# if n>45 and n<200 and n%4==0 and n%5==0 :
#     print("ASCII number of entered number is : ", chr(n))

# 21.wap to checking if a string contains a substring
# s="python programming language"
# s ="hello world"
# s1=eval(input("Enter the string : "))
#
# if s1 in s :
#     print("Entered strig is a part of given string")


#  22.wap to check whether a character is in the alphabet or not,if it is alphabet,store the value inside a dict(key as a character and value as a ascii value)

# a1=eval(input("Enter the character : "))
# if a1.isalpha():
#     print({a1 : ord(a1)})

# #  23.wap to check whether a character is in uppercase or not,if uppercase,convert to lowercase and store the value inside the dictionary (character as key and ascii as value) take user input
#
# s1=eval(input("Enter the character : "))
# if s1.isupper() :
#     print(s1.lower())
#     print({s1.lower() : ord(s1)})