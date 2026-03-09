
# ************************        REGULAR EXPRESSIONS      ********************************
"""
--> If we want to represent group of string according to a particular format then we should go for regular expressions
--> If we want to perform regular expressions then we need to import re

--> The application areas of Regular Expression are :
1 : To develop pattern matching applications
2 : To develop communication protocols like ip address, emails

--> Important functions of re module :
1 : match()
2 : fullmatch()
3 : search()
4 : findall()
5 : sub()
6 : subn()
7 : split()

"""

import re
s="good evening guys"

'''
1 : match() : WE use match function to check whether the given pattern is present at the beginning of the target string
              If the match is available it will return match object otherwise it return None
              v_n=re.match("pattern",source_string)
'''

# Example 1 :
'''
x=re.match("good",s)
print(x)   # <re.Match object; span=(0, 4), match='good'>

print(x.start())   # 0
print(x.end())     # 4
print(x.group())   # good
'''



"""
2: fullmatch() : We use fullmatch() function if we want to match complete pattern or string with the given target or source string
                 Complete string should be matched according to given pattern
                 If complete string matched then it returns match object otherwise it returns None
        syntax : v_n=re.fullmatch("pattern",source_string)
"""

'''
s1="good evening guys"

x1=re.fullmatch("good evening",s1)
print(x1)
x2=re.fullmatch("good evening guys",s1)
print(x2)           # <re.Match object; span=(0, 17), match='good evening guys'
print(x2.start())   # 0
print(x2.end())     # 17
print(x2.group())   # good evening guys

x3=re.fullmatch("evening",s1)
print(x3)   # None
'''


"""
3 : search() : We use search() function if we want to search the given pattern or string in the given target string
               If match is available then it returns the match object which represent first occurance of the match
               v_n=re.search("pattern",sourcestring)
"""
# Example 3 :
'''
s1="good evening guys"

z=re.search("d",s1)
print(z)

z1=re.search("g",s1)
print(z1)

z2=re.search("u",s1)
print(z2)

z3=re.search("x",s1)
print(z3)
'''


"""
4 : findall() : 
"""


#           # RE EXAMPLES



# # 1 : matches any digit number between 0-9
import re
# a="The cost of the book is 100"
# x=re.findall('[0-9]',a)
# print(x)
# x1=re.findall('\d',a)
# print(x1)





# 2: matches only lower case letter and upper case letters

"""
b="hello HOW ARE YOU"

y=re.findall('[A-Z]',b)
print(y)
y1=re.findall('[a-z]',b)
print(y1)
"""


# 3 : write a program to count number of white spaces in a given string

'''
c="HELLO world welcome to python hi how are you. Hi how are you"
z=re.findall(" ",c)
print(z)
print(len(z))

z1=re.findall("\s",c)
print(z1)

z2=re.findall('[ ]',c)
print(z2)

'''



# 4 : Sum all the numbers in the below string


'''
word="PYTHON12nREG567exp2"
total=0
digit=re.findall(r'\d',word)
print(digit)
for i in digit:
    total=total+int(i)
print(total)
'''



# 5 : match everything apart from numbers btn 0-9

'''
a="The total cost of book is Rs. 100"
d=re.findall('[^0-9]',a)
print(d)
'''



# 8 : Extracting file with extension

'''
s=("Downloading archive.zip file to download folder python hero.py and afternoon.text and slicing.jepg")
a=re.findall('[A-Za-z]+\.[A-Za-z]+',s)
print(a)
'''

# 9 : #9.wap to extract only pincode
'''
s="Bangalore pincode is 560001 and area code is BSK234567 and state code is KAR123"

d=re.findall(r'\b[A-z]+\d+',s)
print(d)
'''


# 10.wap to print the AADHAR CARD numbers

'''
k="my aadhar number is 1234-4567-8910"

a1=re.findall(r'\d{4}-\d{4}-\d{4}',k)
print(a1)


'''



# 11.wap to print the pan card number

'''
a="my pan number is ABCDE1234X and other number is PQRST5678W and id is 123abcd45"
x2=re.findall('[A-z]{5}[0-9]{4}[A-Z]{1}',a)
print(x2)
'''





# 12.How to fetch the protocols

# a="https://www.google.com"

# o/p--->['https', 'www', 'google', 'com'] (i want first output like this )

# o/p--->['https://www.google.com']        (second output)

'''
y=re.findall('[a-z]+',a)
print(y)  # output in list

y1=re.findall('.+',a)
print(y1)  # output in list

y2=re.findall()
'''





# 13.creating acronyms of the file format

file_format=["Graphic Interchange Format",
              "Advanced Audio Coding",
            "HyperText Markup Language",
             "Content Management System",
            "Windows Media,Audio",
            "Comma Separated values"]

# o/p-->GIF,AAC,HTML,CMS,WMA,CSV

'''
for i in file_format:
    match=re.findall('[A-Z]',i)
    # print(match)
    print("".join(match))
'''




# 14.wap to match email ids

'''
emails='["test.user@company.gov","test_user@company.edu","123test-T.user@company.in","testing@company","pspider@company.in"]'
for i in emails:
    x=re.findall('.+',i)
    print(x)
'''

# 15.matching phone numbers


phonenumbers=["123-345-0987","456-9832-098","800-987-4756","080-1029384727","123-345-12","900-938-0987"]
'''
for i in phonenumbers:
    y9=re.findall('.+', i)
    print(y9)
'''

"""
for i in phonenumbers:
    match=re.findall('\d{3}-\d{3}-\d{4}',i)
    print(match)
"""



# 16.replace whitespace with newline characters

'''
s="helloworld welcome to python"
z=re.sub(' ','\n',s)
print(z,end=" ")

'''



# 17.replace all digits with **

'''
s="hello 123 mic testing 123 123"
v=re.sub('\d','**',s)
print(v)

'''


"""
ext='Important dates : 25-12-2025, 2025/09/11, 01January2023'
import re
# match=re.findall('\d{2}-\d{2}-\d{4}.+\D.+\d+\d',ext)
# match=re.findall(r'\d{2}-\d{2}-\d{4}|\d{4}/\d{2}/\d{2}|\d{2}[A-Za-z]\d{4}',ext)
match=re.findall(r'\S+[0-9]+\d+\w',ext)
print(match)
"""


'''
phno=['123-345-0987','456-9832-098','800-987-6754','080-1076543','123-345-12','900-932-0965']
import re
for i in phno:
    match=re.findall('\d{3}-\d{3}-\d{4}',i)
    print(match)
'''