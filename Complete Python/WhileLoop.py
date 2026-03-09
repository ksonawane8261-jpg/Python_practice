#1 : WAP to find the length of the string without using inbuilt function
"""
s='hello python students'
# print(len(s))
cnt=0
for i in s:
    cnt=cnt+1
print(f"Length of {s} is : ",cnt)
#Length of hello python students is :  21
"""

# 2 : WAP to reverse a string without using inbuilt function
"""
s='hello python'
# print(s[::-1])
res=''
for i in s:
    res=i+res
print(f"Reverse of given string {s} will be : ",res)
# Reverse of given string hello python will be :  nohtyp olleh
"""

# s='hello python'
# s1=reversed(s)
# print(list(s1))


# 3 : WAP to one string with another  :  eg : hello world ---> hello Universe
"""
s='Hello World'
u='Universe'
r=' '
for i in s.split():
    if i =='World':
        r += u
    else:
        r = i + ''
print(r)
# HelloUniverse
print()

if 'World' in s:
    s1=s.replace('World','Universe')
    print(s1)
# Hello Universe
"""

# 4 : WAP to convert string into a list and vice versa

# s='hello world'
# print(s.split())   # ['hello', 'world']
# print(' '.join(s.split()))   # hello world
"""
l=[]
st=''
for i in s:
    if i != ' ':
        st+=i
    else:
        l+=[st]
        st=''
l+=[st]
print(l)
"""
# string to list conversion
"""
l=[]
for i in s:
    l+=[i]
print(l)    # ['h', 'e', 'l', 'l', 'o', ' ', 'w', 'o', 'r', 'l', 'd']
"""

# list to string
"""
l=[]
st=' '
for i in l:
    st+=i
print(st)
"""


# 5 : WAP to convert 'hello welcome to python' to comma separated string
"""
s='hello welcome to python'
for i in s.split():
    print(i,end=",")  # hello,welcome,to,python,
print()
print(','.join(s.split()))  # hello,welcome,to,python

# s = '@#$%^&hello world@#$%^'
# print(s.strip('@#%$^&'))
"""


# 6 : WAP to print alternate characters from a given string
"""
s='hello python'
# print(s[::2])    # hlopto

for i in range(0,len(s),2):
    print(s[i],end="")      # hlopto
"""


# 7 : WAP to print ascii values in string
"""
s='hello python'
d={}
for i in s:
    d[i]=ord(i)
print(d)
# {'h': 104, 'e': 101, 'l': 108, 'o': 111, ' ': 32, 'p': 112, 'y': 121, 't': 116, 'n': 110}
"""


# 8 : WAP to convert upper case into lower case and vice versa
"""
def swap_case(s,s1=''):
    for i in s:
        if 'a'<= i <='z':
            s1+=chr(ord(i)-32)
        else:
            s1+=chr(ord(i)+32)
    return s1
print(swap_case('helloworld'))   # HELLOWORLD
print(swap_case('HELLOWORLD'))   # helloworld
"""


# 9 : WAP to swap 2 numbers without using third number
"""
a=45
b=76
a=a+b  # 45+76 = 121
b=a-b  # 121-76 = 45
a=a-b  # 81-5 = 76
print(f"a={a},b={b}")  #a=76,b=45

print() # using 3rd variable

a1=67
b1=87
c=0
a1=b1+c
b1=a1+c
c=a
print(f"a1={a1} and  b1={b1}")
print()

l=[2,4]
for i in range(len(l)-1):
    l[i],l[i+1]=l[i+1],l[i]
print(l)  # [4, 2]
"""


# 10 : WAP to merge two strings

l1=[1,3,5,7]
l2=[2,4,6,8]
l3=[3,6,9,12]
l4=[]
for i in zip(l1,l2):
    l4.append(i)
print(l4)         # [(1, 2), (3, 4), (5, 6), (7, 8)]

print(*l1,*l2)    # 1 3 5 7 2 4 6 8