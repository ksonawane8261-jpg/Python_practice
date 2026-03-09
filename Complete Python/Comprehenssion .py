"""
# TRANSFER STATEMENTS : break , continue , pass all are keywords.

1 . break    : It is a stop condition. It will terminate the code at specified position and comes out of the block It will not continue next iteration.

2. continue  : It will skip the current iteration and control goes to next iteration and keep moving till stop condition meet

3. pass      : It is used for no operation purpose ... to avoid any error we use pass...to make code clean



"""


#  ************************   COMPREHENSION    ****************
'''
--> Comprehension is a short and simple way to create new list or set or dictionary
    from existing data using a single line of code
--> there are 3 types of comprehension : 
    1 : list
    2 : set
    3 : dictionary
--> Expression can be insertion/updation/print

--> Comprehension is not possible with string and tuple because
--> for string : When we try to implement comprehension wih string It will consider the complete 
    statement as a normal string
    
--> for tuple : when we try same with tuple it will create generator object not tuple object
 

'''



"""
 *****************   List Comprehension   ********************

--> List Comprehension is an elegant way to define and create list based on existing list
--> List can identify when it receives a string or tuple and work on it like list
--> List Comprehension can utilize conditional statements to modify existing list
--> in list Comprehension we cant use loop control statements also cant use while loop
 

syntax 1 : When we dont have any condition

           var_name[ expression for loop condition ]

syntax 2 : When we have only if condition

           var_name[ TSB for loop condition if condition ]

syntax 3 : When we have both if and else condition

           var_name[ TSB if condition else block for loop condition ]




#  ******************** Dictionary  Comprehension  ***********************


syntax 1 :  When we dont have any condition

            var_name{ key:value for loop condition }

syntax 2 :  When we have only if condition

            var_name{ key:value for loop condition if condition }

syntax 3 :  When we have both if else condition

            var_name{ key:value if condition else block for loop condition }

"""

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


'''
x=["walmart","selenium","hero","queen","king","fb"]

x1=[]
for i in x:
    if len(i)%2==1:
        x1.append(i)
print(x1)


print([i for i in x if len(i)%2==1])

'''
'''
l=[]
for i in range(1,101):
    if i%2==0:
        l.append(i)
print(l)

print([i for i in range(1,101) if i%2==0])
'''

'''
l=["hey","hello","good","evenings","python"]
print(tuple(enumerate(l)))


for i in range(0,len(l)):
    print(i,l[i])
'''

# l=("hey","hello","good","evenings","python")
# print([(i,l[i]) for i in range(0,len(l) )])


# wap to check len of string present in tuple if len is even append as it is else reverse it and append

'''
l=("hey","hello","good","evenings","python")


t=[]
for i in l:
    if len(i)%2==0:
        t.append(i)
    else:
        i[::-1]
print(tuple(t))
'''

'''
l=("hey","hello","good","evenings","python")
print([i if len(i)%2==0 else i[::-1] for i in l])
'''


# SET COMPRENSSION

# print({i for i in x if len(i)%2==1})              # same as list only boundary conditions change

# print({(i,l[i]) for i in range(0,len(l) )})




# for dictionary

'''
y="python coding class"
d={}
for i in y:
    d[i]=ord(i)
print(d)

print({i:ord(i) for i in y})

'''

'''
y="python coding class"
d={}
for i in y:
    d[i]=y.count(i)
print(d)

print({i:(y.count(i)) for i in y})

'''

'''
y="hey guys good afternoon welcome to the python session"
x=y.split()
# print(x)
d={}
# for i in range(0,len(x)):
for i in x:
    # x = y.split()
    # # print(x)
    if len(i)%2==0:
        d[i]=len(i)
    else:
        d[i]=i[::-1]
print(d)



print({i:len(i) if len(i)%2==0 else i[::-1] for i in x})

'''

'''

z={1:"hello",5:"hi",67:89,'s':'[1,2,3]',999:555}
d={}
for i,j in z.items():
    d[j]=i
print(d)

print{j:i for i,j}

print{j:i for i,j}

'''

'''
z={1:"hello",5:"hi",67:89,'s':'[1,2,3]',999:555}
d1={}
for key,value in z.items():
    if isinstance(value,str):
        d1[key]=value[::-1]
    else:
        d1[key]=value
print(d1)


print({key:value[::-1] if isinstance(value,str) else value for key,value in z.items()})

'''

'''
y="hey guys good afternoon welcome to the python session"
x=y.split()
d={}
for i in enumerate(x):
    # print(i)
    d[i]=i
print(d)
'''

#  comprenssion

'''
y="hey guys good afternoon welcome to the python session"
x=y.split()
print(dict(i for i in enumerate(x)))
'''


'''
y="hey guys good afternoon welcome to the python session"
d={}
x=y.split()
for i,j in enumerate(x):
    d[i]=j
print(d)
'''

'''
y="hey guys good afternoon welcome to the python session"
x=y.split()
print({i:j for i,j in enumerate(x)})
'''
