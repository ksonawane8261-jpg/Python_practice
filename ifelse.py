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
#     print("character in uppercase")333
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
#     #D["d"]="dog # or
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