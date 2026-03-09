"""

# 1 :  ANONYMOUS FUNCTION : LAMBDA FUNCTION

- anonymous function is a function that is defined without a def keyword
- Anonymous function is defined using " lambda " keyword
- It can take any number of arguments

- SIMPLE LAMBDA FUNCTION SYNTAX :
           new_var = lambda arg1,agr2,arg3...:expression / return_value

- lambda function with if-else statement
            lambda arg1,arg2,arg3,...: TSB if condition else FSB

- lambda functions with comprehension
            lambda agr1,arg2,arg3,... : comprehension

# DRAWBACKS :

 - we cant write return keyword
 - we cant return multiple values, if we want return explicitly we should enclosed in tuple format
 - we cant use equal(+=) / (=) operator
 - we cant use for looping statements (if we want to use then we should write comprehension)




# 2 : Map  : inbuilt class

 - map is an inbuilt class , It will take two arguments 1: function name and 2: iterable
 - it will pass an element one by one from iterable to the function
   (It can be a lambda function , normal function, inbuilt function)
 - SYNTAX :
            map(function_name, iterable1,iterable2,...)
            #OR
            var_name= lambda arg1,arg2,arg3,...: expression
            print(list(map(var_name,arg1,arg2,arg3,..)))

 - The output of map will be in object format, to get the correct output we should type cast or do looping
 - Whenever we are writing "function_name" in map, we should not write function_name with brackets
 - When we are passing multiple iterables the length should be same length else data loss will be happen
 - It will pass the same indices of multiple iterable to multiple arguments specified in the function
 - Number of iterables should be the same as number of arguments specified in function



# 3 : FILTER : INBUILT CLASS

 - filter is an inbuilt class which is used to filter default values
 - It will accept only 2 arguments that are " function and iterable "
 - if the function is returned output as default value then it will filter that input
 - If the function is not returning any default value then it will keep the input
 - The output of the filter will be object format
 - SYNTAX :
            var_name=lambda arg1,arg2,agr3,.. : expression
            print(list(filter(var_name,iterable)))
 - NOTE : No need to specify map() class when we used filter , because filter itself
   only passes the input to function

"""



# Lambda function example

#lambda examples// Anonymous function

# 1.wap to find square and cube of given number

'''
x=lambda a:(a**2,a**3)
print(x(7))
'''

# 2.wap to check the given number is palindrome or not

'''
y=lambda p:p==p[::-1]
# print(y("madam"))
# print(y("sql"))
'''


# 3.wap to convert negative number to positive number

'''
z=lambda n:abs(n)
print(z(-8))
'''

# ***********29 august 2025  ****************

# 1 :using lambda square of even number and cube of odd number
"""
even_odd=lambda a:(a**2) if a%2==0 else (a**3)
print(even_odd(4))
print(even_odd(7))

# OR

n=eval(input("Enter any number : "))
even_odd=lambda num:(num**2) if num%2==0 else (num**3)
print(even_odd(n))
"""



# 2 : using comprehension square of even number and cube of odd number
'''
l=[11,22,33,44,57]
even_num=lambda num : [i**2 if i%2==0 else i**3 for i in num]  # syntax of comprehension : [TST if cond else block for loop]
print(even_num(l))
'''


# 3 : convert negative number to positive number





# 4 : get keys and values
"""
a={"hello":"sony","how":"are","you":"bye"}
# get_key=lambda k:[i for i in k]
# print(get_key(a))  # ['hello', 'how', 'you']

get_val=lambda k:[k[i] for i in k]
print(get_val(a))  # ['sony', 'are', 'bye']
"""



# 8 : return list of square of numbers in a list
'''
l=[2,3,4,5,6]
get_squ=lambda squ:[i**2 for i in squ]
print(get_squ(l))
# [4, 9, 16, 25, 36]
'''


# 9 :return list of palindrome
"""
l=["nayana","kayak","mom","school","bag","dad"]
Check_pal=lambda pal:[i for i in pal if i==i[::-1]]
print(Check_pal(l))
# ['kayak', 'mom', 'dad']
"""


# 10 : print numbers present in list with there corresponding indices pair
'''
l=[100,200,300,400,500]
num_index=lambda num : list(enumerate(num))
print(num_index(l))
# [(0, 100), (1, 200), (2, 300), (3, 400), (4, 500)]
'''

# l=[100,200,300,400,500]
# num_index=lambda num : [(enumerate(num))]
# print(num_index(l))



#   MAP FUNCTION
"""
s=[11,12,13,14,15]

x=lambda n:[i**2 for i in n]
print(x(s))

y=lambda i:i**2
print(list(map(y,s)))

x=lambda i:i%2==0
print(list(map(x,s)))
print(list(filter(x,s)))

"""

"""
x1=["Rohit","Ravi","Virat","surya","mahii"]

y=lambda i:i[0]=="R"
print(list(map(y,x1)))
print(list(filter(y,x1)))

"""


# MAP EXAMPLES


"""
# 1: wap to create a list of last characters from each name
names=["manu","lohit","jivago","wank","yaseen"]

z=lambda i:i[-1]
print(list(map(z,names)))
"""

# wap to create a list of first characters from each name

"""
names=["manu","lohit","jivago","wank","yaseen"]
first_char=lambda  i:i[0]
output=map(first_char,names)
print(list(output))
print(list(output))
# ['m', 'l', 'j', 'w', 'y']

# or with user defined function

def FirstChar(i):
    return i[0]
print(list(map(FirstChar,names)))
#['m', 'l', 'j', 'w', 'y']
"""

# print(list(map(lambda  i:i[0],["manu","lohit","jivago","wank","yaseen"])))
# ['m', 'l', 'j', 'w', 'y']



# 2 : wap to return list of names and length of pair

"""
names = ["laptop","mouse","board","house","week"]

z1=lambda n:(n,len(n))
print(list(map(z1,names)))

"""

'''
# 3 : wap to print sum of indices from both list

l1=[2,3,4,5,6]
l2=[3,4,5,8,9]

z2=lambda l1,l2:l1+l2
print(list(map(z2,l1,l2)))
'''




# 4 : wap to make a pair of names and age

"""
names=["a","b","c","d"]
age=[20,35,21,56]

z3=lambda n:n
print(list(map(z3,zip(names,age))))

"""



# 5 : wap to return if the key is individual returns its type value else return its type individual

"""

d={10:"ten","hai":"value",(1,2,3):"colln",1.2:"decimal"}
x=lambda i:f'{i}' if isinstance(i,(int,float,complex,bool)) else f'{i,type(i)}'
print(list(map(x,d)))

"""




 # FILTER EXAMPLES


 # 1 : wap to return a list having only even values

"""
l=[4,3,5,6,7,8,10]

x=lambda i:i%2==0
print(list(filter(x,l)))

"""


# 2 : wap to return a list having only flowers

"""
l=["sun flower","banana tree","lily flower","lotus flower","marigold flower"]

x3=lambda i:i.endswith("flower")
print(list(filter(x3,l)))

"""


# 3 : wap to return a list having elements which are starting with consonants
# l=["hello","guys","please","respond","to","insta","computer"]

"""
l=["hello","guys","please","respond","to","insta","computer"]

r=lambda i:i!="aeiou"
print(list(filter(r,l)))

"""

# 4.waf to build a list with only even length strings using filter

"""
k=["apple","google","walmart","fb","insta","act","zomato"]

k1=lambda i:len(i)%2==0
print(list(filter(k1,k)))

"""

# 5.waf to return only positive values in the list using filter

"""
m=[-5,-6,9,-34,90,-28,78,100,89,45,-65]

m1=lambda i:i>=0
print(list(filter(m1,m)))

"""