
#         REGULAR EXPRESSION


# REGULAR EXPRESSION EXAMPLE

import re

#1.matches any number between 0-9

'''
a="The cost of the book is Rs.100"
x=re.findall('[0-9]',a)
x1=re.findall('[0-9]+',a)
x3=re.findall('\d',a)
print(x)
print(x1)
print(x3)

'''


# #2.matches only lower case letter and upper case letter

'''
b="hello HOW ARE YOU"
y=re.findall('[A-Z]',b)
y1=re.findall('[a-z]',b)
print(y)
print(y1)
'''



# 3.write a program to count the number of white space in a given string

'''
c="HELLO world welcome to python Hi how are you. Hi how are you"
z=re.findall(' ',c)
z1=re.findall('\s',c)
print(len(z))
print(len(z1))

'''


# #4.sum all the numbers in the below string

'''
word="PYTHON12nREG567exp2"
total=0
match=re.findall('[0-9]',word)
print(match)
for i in match:
    total=total+int(i)
print(total)
'''

# #5.matches everything apart from numbers between 0-9

'''
a="The cost of the book is Rs.100"
n=re.findall('\D',a)
n1=re.findall('[^0-9]',a)
print(n)
print(n1)
'''

# #6.matches everything apart from "a","b","c","d"

'''
b="abcdefghijklmnop"
s=re.findall('[^a-d]',b)
s1=re.findall('[^abcd]',b)
print(s)
print(s1)
'''

# #7.matches only those characters accepts digit

'''
word="@hello12world34welcome!123"
m=re.findall(r'\d',word)
m1=re.findall(r'[0-9]+',word)
print(m)
print(m1)
'''

# #8.extracting file with extension

'''
s="Downloading archive.zip file to download folder python hero.py and afternoon.txt and slicing.jpeg"
e=re.findall('[A-Za-z]+\.[a-z]+',s)
print(e)
'''



#9.wap to extract only pincode

'''
s="Bangalore pincode is 560001 and area code is BSK234567 and state code is KAR123"
p=re.findall(r'\b[0-9]+',s)
print(p)
'''

# 10.wap to print the AADHAR CARD numbers

'''
s="my aadhar number is 1234-4567-8910"
a=re.findall('\d{4}-\d{4}-\d{4}',s)
print(a)
'''


# 11.wap to print the pan card number

'''
a="my pan number is ABCDE1234X and other number is PQRST5678W and id is 123abcd45"
p1=re.findall('[A-z]{5}[0-9]{4}[A-Z]{1}',a)
print(p1)
'''


# 12.How to fetch the protocols

'''
a="https://www.google.com"
# o/p--->['https', 'www', 'google', 'com'] (i want first output like this )
# o/p--->['https://www.google.com']        (second output)

x1=re.findall('[a-z]+',a)
x2=re.findall('.+',a)
print(x1)
print(x2)

'''


# 13.creating acronyms of the file format

'''
file_format=["Graphic Interchange Format",
              "Advanced Audio Coding",
            "HyperText Markup Language",
             "Content Management System",
            "Windows Media,Audio",
            "Comma Separated Values"]

# o/p-->GIF,AAC,HTML,CMS,WMA,CSV


for i in file_format:
    match=re.findall('[A-Z]',i)
    # print(match)
    print("".join(match))
'''



# 14.wap to match email ids

'''
emails=["test.user@company.gov","test_user@company.edu","123test-T.user@company.in","testing@company","pspider@company.in"]
for i in emails:
    e2=re.findall('.+',i)
    print(e2)

'''

# 15.matching phone numbers

'''
phonenumbers=["123-345-0987","456-9832-098","800-987-4756","080-1029384727","123-345-12","900-938-0987"]

for i in phonenumbers:
    ph=re.findall('[0-9]+',i)
    print(ph)
    #OR
    ph1=re.findall('\d{3}\d{3}\d{4}',i)
    print(ph1)
    #OR
    ph2=re.findall('\d{3}\d{4}\d{3}',i)
    print(ph2)

'''

# 16.replace whitespace with newline characters

'''
s="helloworld welcome to python"
r=re.sub(' ','\n',s)
print(r)
'''



# 17.replace all digits with **

'''
s="hello 123 mic testing 123 123"
d=re.sub('[0-9]','**',s)
d1=re.sub('\d','**',s)
print(d)
print(d1)

'''