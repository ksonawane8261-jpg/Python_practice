#                           *  ASSIGNMENT QUESTIONS  *


# 1.wap to Sum of numbers

'''
s = 'Sony12India567pvt21ltd'
sm=0
for i in s:
    if i.isdigit():
        sm=sm+(int(i))
print(f"sum of all digits is {sm}")

'''

# 2.Print all the missing numbers from 1-10 in the below list

'''
l = [1, 2, 3, 4, 6, 7, 10]
l1=[]
for i in range(1,11,1):
    if i not in l1:
        l1.insert(i-1,i)
print(f"list of all numbers from 1 to 10 is : {l1}")

'''



# 3.WAP to remove duplicates from the list without using inbuilt function

'''
d=[1,2,3,4,5,6,7,1,2,3,4]
d2=[]
c=0
for i in d:
    if i not in d2:
        d2.append(i)
        c=c+i
print(f"after removing duplicates list will be {d2}")

'''


# 4.wap to replace all the character with "-" if the characters occurs more than once in a string
# s="hellohai"
# o/p---->-e--o-ai

'''
s="hellohai"
for i in s:
    if s.count(i)>1:
        s=s.replace(i,"_")
print(s)

'''


# 5.WAP to print all numeric values in a list

'''
l = ['apple', 123, 'google', '45.6', 'yahoo', [1,2,3],True, (1,3,7), 6+3j]

for i in l:
    if isinstance(i,(int,float,complex,bool)):
        print(i,end=" ")
'''

# 6.wap to create a new list, of individual and collection data type from list

'''
data=[20.12,True,[10,20],"super",{1,2},{"a":10},100,(8,9)]
individual=[]
collection=[]
for i in data:
    if isinstance(i,(int,float,complex,bool)):
        individual.append(i)
    else:
        collection.append(i)
print(individual)
print(collection)

'''



# 7.wap to print author name in books dictionary

'''
books={"love story":["Harish",30],"biography":["padam",150],"animals":["vimala",75]}
for i in books:
    print(books[i][0])
'''



# 8.wap to create a dictionary characters and its count pair

'''
char=["a","M","i","A","M","I","i","H","a","H"]
d={}
for i in char:
    d[i]=char.count(i)
print(d)

'''



# 9.wap to group fruit name and country pair

'''
d={"apple":45,"mango":67,"cherry":90,"berry":23}
p={"Kashmir":"India","America":"us","UK":"Toronto","Africa":"Uganda"}
for i in zip(d.keys(),p.values()):
    print(i,end=" ")

'''



# 10.wap to group fruit name and country pair only if a fruit is even length

'''
d={"apple":45,"mango":67,"cherry":90,"berry":23}
p={"Kashmir":"India","America":"us","UK":"Toronto","Africa":"Uganda"}
for i in zip(d.keys(),p.values()):
    if len(i[0])%2==0:
        print(i,end=" ")
        
'''


# 11.wap to sum of same index element from l1,l2,l3

'''
l1=[10,20,30,40]
l2=[78,44,11,99]
l3=[1,2,3,4]
l=[]

# for i in zip(l1,l2,l3):
#     l.append([l1[i]+l2[i]+l3[i]])
# print(l)

for i in range(0,len(l1)):
    l.append((l1[i]+l2[i]+l3[i]))
print(l)

'''


# 12.wap to pair values of both dictionary

'''
d={"apple":45,"mango":67,"cherry":90,"berry":23}
p={"Kashmir":"india","America":"us","UK":"Toronto","Africa":"Uganda"}
for i in zip(d.values(),p.values()):
    print(i,end=" ")

'''

