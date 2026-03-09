#               FOR LOOP PROGRAMS

# 1.	wap to traverse through a string and print each character

"""
s=eval(input("Enter any string : "))
for i in s:
    print(i,end=" ")

print()

          # OR
for j in range(len(s)):
    print(s[j],end=" ")

"""
from ftplib import FTP_TLS
from itertools import count
from operator import index
from tkinter.font import names

# 2.	wap to traverse through a dictionary

"""
d = {'a':"hello", 'b':100, 'c':45.55, 'd':True}
for i in d:
    print(d[i],end=" ")

"""

# 3.     wap to traverse through an iterable and fetch each element.(all list,set,tuple)

"""

l = [10,20,30,40,50]
for i in l:
    print(i,end=" ")

print()

t = ("hii", "bye", "python",True,75.55)
for i in t:
    print(i,end=" ")

print()

s = {10,20,"hello",True,75.55}
for i in s:
    print(i,end=" ")

"""


# 4.	wap to iterate over a string in reverse direction.

"""

s=eval(input("Enter any string : "))
for i in s[::-1]:
    print(i,end=" ")

"""

# 5.	wap to print index as well as character of the string

"""
s= eval(input("Enter any string : "))
for i in enumerate(s):
    print(i,end=" ")

print()

for i in range(len(s)-1):
    print(i,s[i],end=" ")

"""


# 6.	wap to access dictionary keys and values using enumerate and other methods.

"""
d = {1:100,2:200,3:300,4:400}
for i in d:
    print(i,d[i])

print()

# for i in enumerate(d):
    # print(i)

print()
# ACCESSING THE KEYS

for key in d.keys():
    print(key,end=" ")

print()

for key in d:
    print(key,end=" ")

print()

# ACCESSING VALUES

for key in d:
    print(d[key],end=" ")
print()
for value in d.values():
    print(value,end=" ")
print()
for key,value in d.items():
    print(key,value)

"""


# 8.  wap to create a dictionary of characters and its ASCII value pair by taking string as input

"""

s=eval(input("Enter any string : "))
d={}
for i in s:
    d[i]=ord(i)
print(d)

"""


# 9 . wap to create a dictionary of word and its length pair from a string(sentence).

"""

s = "python is an easiest programming language"
d={}
x=s.split()
for i in x:
    d[i]=len(i)
print(d)

"""


# 10. wap to create a dictionary of index and character pair of a string.

"""
s = "good morning"
d={}
for i in s:
    d[i]=s.index(i)
print(d)

print()

d={}
for i,j in enumerate(s):
    d[i]=j
print(d)

"""


# 11. wap to create a dictionary with word and its count pair from the given sentence.

"""

s = "my day is good day or bad day or just a day"
x=s.split()
# print(x)
d={}
for i in x:
    d[i]=x.count(i)
print(d)

"""


# 12. wap to print fibonacci series.

"""
n1=0
n2=1
for i in range(10):
    # print(n1,end=" ")
    temp=n1+n2
    n1=n2
    n2=temp
print(f"The 5th fibonacci value is: {n1}")

"""

# 14.wap to print prime numbers from 1 to 10

"""

# n=eval(input("Enter any number : "))
# for i in range(1,n):
#     print(i,end=" ")

n = int(input("Enter any number : "))
for i in range(2,n-1):
    if n % i == 0:
        break
else:
    print("its a prime number")

"""

# 15.wap to print nth prime numbers.(while loop, one extra variable)

"""

n=eval(input("Enter any number : "))
for i in range(2,n-1):
    if n % i == 0:
        break
    else:
        print("Its a prime number")

"""


# 16. wap to use enumerate,reversed,zip and zip_longest with any iterable.

"""

str1 = "hello"
str2 = "good"

print(list(enumerate(str1)))
print(tuple(enumerate(str2)))
print(list(reversed(str1)))
print(tuple(reversed(str2)))
print(list(zip(str1,str2)))

from itertools import zip_longest

print(list(zip_longest(str1,str2)))
print(tuple(zip_longest(str2,str1)))

print(list(zip_longest(str1,str2,fillvalue=100)))
print(tuple(zip_longest(str1,str2,fillvalue="No Value")))

"""


# 17.wap to check the very first integer which is greater than 400 and print it.

"""
l = [10,50,80,600,400,300,100]
for i in l:
    if i >400:
        print(i,end=" ")

"""


# 18.wap to print odd numbers 0 to 9 using continue keyword

"""
for i in range(0,10):
    if i%2==0:
        continue
    print(i,end=" ")

"""

# 19. demonstrate using of pass keyword

"""

for i in range(10):
    if i>10:
        pass

"""


# 20. wap to print 1 to 20 numbers using break statement in while loop:

"""
i=0
while i<=20:
    if i==15:
        break
    print(i,end=" ")
    i=i+1

"""



# ASSIGNMENT :
# ON FOR LOOP:


# 1.   wap to create a dictionary with character and index value.

"""
s=eval(input("Enter a string : "))
d={}
for i in range(0,len(s)):
    d[i]=s[i]
    
print(d)

"""

# 2.  wap to sort the characters of the string (alphabets followed by digits)



# 3. wap to print a character repeatedly as many times as mentioned in consecutive
# 	digit( i/p: a4b3c2   o/p: aaaabbbcc)


# 4. wap to perform the following (i/p: a4k3b2  o/p: aeknbd)


# 5. wap to remove duplicate characters from the given string.
"""
s="python programming"
s1=[]
for i in s:
    # print(i,end=" ")
    if i not in s1:
        s1.append(i)
print((s1))
"""


# 6. wap to find number of occurances of each character present in the given string.

"""

s="python programming"
d={}
for i in s:
    d[i]=s.count(i)
print(d)
"""

# 7. wap to display unique vowels present inside the given string.



# 8. wap to read a tuple from the user and print its sum and average.

"""
t=eval(input("Enter tuple : "))
sm=0
for i in t:
    sm=sm+i
    # a=sm/t(i)
print(sm)
# print(a)

"""

# 9. wap to eliminate duplicates present in the list by reading list from user.

"""
l=eval(input("Enter list of elements : "))
l2=[]
for i in l:
    if i not in l2:
        l2.append(i)
print(l2)

"""

# 10. wap to read dictionary from user and find the sum of values if they are integer.
# ERROR
"""
d=eval(input("Enter dictionary elements : "))
ttl=0
for i in d:
    # print(d[i])
    if isinstance(d[i],int):
        ttl=ttl+1
print(ttl)

"""

# 11. write a program to create a dictionary to get only the duplicate items and
# 	 the number of times the item is repeated in the list.
# Names=[“apple”,“yahoo”,“google”, “apple”, “yahoo”, “facebook”, “apple”, “gmail”, “gmail”, “gmail”]
"""

name=["apple","yahoo","google","apple","yahoo","facebook","apple","gmail","gmail","gmail"]
d={}
for i in name:
    d[i]=name.count(i)
print(d)

"""


# 12. write a program to get the indices of each item in the below list.
#   	  Names=[“apple”, “google”, “apple”,  “yahoo”, “yahoo”, “facebook”,“apple”, “gmail”, “gmail”, “gmail”]
# 	 o/p should be in dictionary with name and value list pair.

"""

name=["apple","yahoo","google","apple","yahoo","facebook","apple","gmail","gmail","gmail"]

print(dict(enumerate(name)))

"""

# 13. sort the list based on last character of each element.
# 	names = ["steve", "eve", "adani", "bob", "birla", "ambani"]




# 14. sort the dictionary based on keys.




# 15. sort the dictionary based on length of the keys.




# 16. sort the dictionary based on first character of the keys





# 17. sort the dictionary based on last character of keys.
#  	d = {"walmart": 7, "gmail": 5, "google": 6, "flipkart": 8}




# 18. sort the dictionary based on its values.




# 19. sort the elements from the given list. check if they are anagrams and group them into a dictionary


# items = ["eat", "ate", "listen", "silent", "stressed", "tea", "desserts", "hai","hello"]





# 20. wap to get indexes of each item from the list given.

"""
names = ["apple", "google", "apple", "yahoo", "google",  "gmail", "gmail"]
for i in range(0,len(names)):
    print((i,names[i]),end=" ")

print()

print(list(enumerate(names)))

"""


# 21. reverse the value of the dictionary if the value is of type string

"""
d =  {'a': "hello", 'b': 100, 'c': 10.1, 'd': "world"}
for i in d:
    # print(d[i],end=" ")
    if isinstance(d[i],str):
        print({i:d[i][::-1]},end=" ")
        # print(d)

"""


# 22. wap to get all the duplicates and the number of times the element is repeated in the list
#names = ["apple", "google", "apple", "yahoo", "google",  "gmail",  "gmail", "gmail", "apple","google", "apple", "yahoo", "google",  "gmail"]




# 23. wap to create a dictionary taking keys and values using items in the list. take key as before special character and value as after special character in each element.
# 	l = ["food@table", "lily@flower", "human@walk", "being@work"] o/p: d ={food:table, lily: flower}




# 24. wap to create a dictionary of index value and element pair of any iterable.





# 25.wap to count the number of characters in a string and create a dictionary with character and count pair

# s = "good morning"
# d = {}
# for ch in s:
#     d[ch] = s.count(ch)
# print(d)




# 26.wap to create a dictionary with character and count pair if the character is vowel




# 27.wap to create a dictionary with character and count pair if the character is consonent




# 28.wap to create a dictionary with character and count pair if the character is digit




# 29.wap to create a dictionary with character and count pair if the character is spl characters





# 30. wp to print laptop name only if the price of the laptop is more than 30000 and it should be "i5" generation.

"""
laptop = {"hp":["i5", 20000], "dell":["amd", 18000], "sony":["i5", 45000]}
for i in laptop:
    if laptop[i][1]>30000 and laptop[i][0]=="i5":
        print(i,end=" ")

"""


# 31. wp print only boys name whose age is more than 18.

"""

shadi = {"Sunil":["Male","Bang",19], "Prabhu":["Male","UK",28], "Dingi":["Female","Kashmir", 55], "Atul":["Male","Pune",15]}
for i in shadi:
    # if i[0]=="Male":
        # print(shadi[i][0],end=" ")
        # print(i,end=" ")
        # print(shadi[i],end=" ")
    
    if shadi[i][0]=="Male" and shadi[i][2]>18:
        print(i,end=" ")
"""


# 32. wap to display * in pyramid(assignment)




# 33.wap to print odd numbers from 1 to 10 using continue keyword

"""
for i in range(1,11):
    if i%2==0:
        continue
    else:
        print(i,end=" ")

"""


# 34.wap to print the characters of string in both forward and reverse direction.

"""
s="VIBES CHECKED"
res=""
for i in s:
    print(i,end="")

    res=i+res
print()
print(res)

"""

# ERROR 35.wap to display the positions of substring from the main string(pos of words in sentence)

"""
s="Python is a general purpose programming language"
x=s.split()
s1=eval(input("Enter substring from given string : "))
for i in range(len(x)):
    if s1 in x:
        print(index(s1),end=" ")
"""


# 36. wp list of names which are less than 6 character.

# names=["pune","hydrabad","mumbai","gujarat","delhi","lucknow","bengaluru"]

"""
s="twinckle twinckle little star how i wonder what you are"
x=s.split()
# print(x)
for i in range(0,len(x)):
    if len(x[i]>6):
        print(x[i],end=" ")

"""


# 37. wap to count list elements and print only even numbers from the list
#       i/p: l = [5,10,15,17,88,45,66,73,98]

"""
l = [5,10,15,17,88,45,66,73,98]
cnt=0
for i in range(0,len(l)):
    cnt=cnt+1
    # print(cnt,end=" ")
    if l[i]%2==0:
        print(l[i],end=" ")
"""


# 38. wap to print the elements if the length of list is even, else add one element and make it even.

"""

l=eval(input("Enter list of elements : "))
for i in l:
    if len(l)%2==0:
        print(l)
    else:
        n=eval(input("Enter element to add : "))
        l.append(n)
print(l)

"""



# 39.wap to fetch last character of each word from the given sentence

"""
sen = "india is my country all indians are my brothers and sisters"
x=sen.split()
print(x)
for i in range(len(x)):
    print(x[i][-1],end=" ")

"""

# 40.wap to fetch all even character words from a sentence.

"""
sen = "jony jony yes papa eating sugar no papa"
x=sen.split()
print(x)
for i in range(len(x)):
    if len(x[i])%2==0:
        print(x[i],end=" ")

"""

# 41.wap to check if the word is of odd length from given string and find mid character of each word.
"""
sen= "twinckle twinckle little star how i wonder what you are ?"
x=sen.split()
# print(x,end=" ")
for i in range(len(x)):
    # print(len(x))
    if len(x[i])%2==1:
        print(f"odd length character is", x[i])

        # mid character

"""



