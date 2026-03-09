
# 1. wap to replace one string with another
# s="hello world"
"""
ex:--> hello world------> hello Universe
"""

'''
s="hello world"
x=s.split()
# print(x)
str1=""
for i in x:
    str1=s.replace(i,"universe")
print(str1)
'''


#2. wap to convert "hello welcome to python" to comma separated string
# s="hello welcome to python"
#o/p "hello, welcome, to ,python"

'''
s="hello welcome to python" # not done
x=s.split()
print(x)
str1=""
for i in x:
        # print(f"{i},",end=" ")
        print(i,end=",")

'''

# 3. wap to get below output  # not done
# s="Hi How are you"
#o/p-->"uoy era woH iH"

'''
s="Hi How are you"
s1=""
for i in s:
    x = s.split()
    s1=i+s1
print(s1)
'''

# 4. wap to reverse the values in the dictionary if value is of string type
# d={"a":"apple","one":1,"b":"ball","three":3,"four":4,"n":45.7}

'''
d={"a":"apple","one":1,"b":"ball","three":3,"four":4,"n":45.7}
d1={}
for i in d:
    # print(i,end=" ")
    if isinstance(d[i],str):
        d1[i]=d[i][::-1]
print(d1)

'''


# 5. wap to print all the numbers in below list
# l=["hello","123","hai","python","345"]

'''
l=["hello","123","hai","python","345"]
l1=[]
for i in l:
    # print(i,end=" ")
    if i.isdigit():
        print(i,end=" ")

'''
# 6. wap to print repeated char and count the same in dictionary
# s="helloworld"

'''
s="helloworld"
d={}
for i in s:
    if i not in d:
        d[i]=s.count(i)
print(d)
'''



# 7. wap to create a dictionary of even length words
# names=["apple","google","yahoo","gmail","flipkart","amazon"]

'''
names=["apple","google","yahoo","gmail","flipkart","amazon"]
d={}
for i in names:
    # print(i)
    if len(i)%2==0:
        d[i]=i
print(d)

'''


# 8. How to create a tuple of numbers from 0-10 using range function
'''
a=()
cnt=0
for i in range(0,11,1):
    cnt=cnt+i
    print((i,),end=" ")
print(cnt)

'''

'''
t=[]
cnt=0
for i in range(0,11,1):
    if i not in t:
        t.append(i)
        cnt=cnt+i
print(tuple(t))
'''

    # print(tuple(i,),end=" ")
#     a=()
#     cnt=cnt+i
# print(cnt)


# 9. wap to print largest number in the list without using inbuilt function
# l=[10,30,50,40,60,20]

'''
l=[10,30,50,40,60,20]
print(max(l))
'''
# without using built in function

'''
l=[10,30,50,40,60,20]
largest=l[0]
for i in l:
    # print(i,end=" ")
    if i > largest:
        largest=i
print(largest)
'''


# 10. wap to print all the consonants in the string
# s="hello world"

'''
s="hello world"
for i in s:
    if i not in "aeiou":
        print(i,end=" ")
'''

# 11. wap to count number of capital letters in a string
# s="Hi How are You WelCome To pYthon And its Fun"

'''
s="Hi How are You WelCome To pYthon And its Fun"
cnt=0
for i in s:
    if i.isupper():
        s.count(i)
        cnt=cnt+1
print(cnt)
'''



# 12. wap to count the numbers of occurance of non-special characters in a given
#string
# s="hello@world!welcome!!python hi how are you& where are you"
'''
s="hello@world!welcome!!python hi how are you& where are you"
print(len(s))
non_spl_chr=0
for i in s:
    if i.islower() or i.isspace():
        s.count(i)
        non_spl_chr=non_spl_chr+1
print(non_spl_chr)
'''


















#COMPRENSSION


# LIST COMPRESSION
'''
l=[1,2,3,4,5,6]
l2=[]
for i in l:
    if i%2==0:
        l2.append(i**2)
    else:
        l2.append(i**3)
print(l2)
'''


# print([i**2 if i%2==0 else (i**3) for i in l])



x=["walmart","selenium","hero","queen","king","fb"]
x1=[]
for i in x:
    if len(i)%2==1:
        x1.append(i)
print(x1)


print([i for i in x if len(i)%2==1])


# SET COMPRENSSION

