


# import os
# from contextlib import chdir

# # 1 : getcwd() -> Current working Directory --> if we want to know current location of the folder
# print(os.getcwd())



# 2 : chdir(r 'path') -> change directory --> to navigate from one to anather directory / or change directory
#  To avoid unicode error we have to use raw string as r or R ..... or anather way is to make even slash

# os.chdir(r'C:\Users\hp\Desktop\file handling')
# print(os.getcwd())

# os.chdir('C:\\Users\\hp\\Desktop\\file handling')
# print(os.getcwd())



# 3 : mkdir('folder name') : mk -> make directory --> to create folder
# os.mkdir('pythonstudents')
# os.mkdir('sqlbatch')
# os.mkdir('Selenium')
# os.mkdir("LastFile")




# 4 : listdir() --> To check how many folders are present / or to check total number of folders are present
# print(os.listdir())


# rmdir --> to remove folder or file
# os.rmdir('folder_nam3')



# 5 : rename('oldfilename','newfilename') ---> if we want to rename the file or folder
# os.rename('sql.txt','dt.txt')



# 6 : remove('filename') --->  if we want to remove file   --> work only for file
# os.remove('string.txt')


# 7 : popen('filename') ---> If we want to open file automatically  --> support for file only ---> not for folders
# os.popen('dt.txt')



# 8 : os.rename('old_filename','new_filename') --->  if we want to rename file or folder
# os.rename('dt.txt','newstring.txt')

"""
OPERATIONS ON FILE :






"""
import csv

# from os import getcwd

# IF WE WANT TO CREATE ANY FILE BY USING SYNTAX :  THERE ARE 2 SYNTAX

# METHODS


# 1 : WITH ContextManager  :
# Syntax : with open('file name','mode')


# 2 : WITHOUT ContextManager
# syntax :

    # new_var_name=open("filename",'mode')
    # print(file)


# Example 1 :
#
# import os
# print(os.getcwd())
#
# os.chdir(r'C:\Users\hp\Desktop\file handling')
# print(os.getcwd())


# To create the file ---> use 'x' mode

# file=open('morning.txt','x')
# print(file)   # ---this printing statemen
# t is not mandatory

# FILE PROPERTIES

"""
file=open("morning.txt","w")
print(file.readable())
print(file.writable())
print(file.mode)
print(file.name)
file.close()
print(file.closed)

"""
# import csv

# read mode --> " r "


# 1 : read() : Once we are creating a file if e want to read all the data present in a file that time we go for read() method

# 2 : readline(): readline() method will read single single line at a time

# 3 : readlines(): readlines() method will also read complete data but it will give output in list format

# 4 : read(n) : how many characters we want to read we have to mention n - number of character you want to read


"""
file=open("morning.txt","r")
print(file.read())
# print(file.readline())
# print(file.readlines())
# print(file.read(4))
# print(file.readable())
"""









# CSV FILE


# import os
# print(os.getcwd())
#
# os.chdir(r'C:\Users\hp\Desktop\file handling')
# print(os.getcwd())

"""
#
# with open("happy.csv","a",newline="")as file:
#     x=csv.writer(file)
#     x.writerow(["Navin","EEE",75])
#     x.writerow(["Ravi","CS",88])
#     x.writerow(["Sindhu","Civil",99])
#
#     x.writerows([["Python",1],["webtech",2],["selenium",3],["flask",4]])
#     x.writerows([["Navin","EEE",75],["Ravi","CS",88],["Sindhu","Civil",99]])
"""
"""
# os.popen("happy.csv")
"""

# with open("webtech.csv","w",newline="") as file:
#     x=csv.DictWriter(file.["Fruits":)














import pickle

"""
# s="Python Evening Batch"
#
# x=pickle.dumps(s)
# print(x)
#
# x1=pickle.loads(x)
# print(x1)

"""

# import os
# print(os.getcwd())

# os.chdir(r'C:\Users\hp\Desktop\file handling')
# print(os.getcwd())


'''
with open("lastpart.pkl","wb")as file:
    x=pickle.dump(["abc","xyz","axt","jdgj"],file)
    print(x)

os.popen("lastpart.pkl")
'''


 
'''
with open("lastpart.pkl","rb")as file:
    x1=pickle.load(file)
    print(x1)
'''










# FILE HANDLING ------> 1 FEB 25



import os

# os.getcwd()
# print(os.getcwd())

# os.chdir(r'C:\Users\hp\Desktop\file handling folder')
# print(os.getcwd())

# os.mkdir('morning batch')

# os.mkdir('first folder')

# os.mkdir('second folder')

# os.rmdir('first folder')

# os.remove('file 1.txt')

# os.rename('second folder','last folder')

# os.popen('file2.txt')

# print(os.listdir())


# FILE OPERATION :

# 'r'
# 'w'
# 'a'
# 'x'

# print(os.getcwd())

# os.chdir(r'C:\Users\hp\Desktop\file handling folder')
# print(os.getcwd())


# without contextmanager

# new_var_name=open('filename','mode')

# file=open('file2.txt','r')
#
# # print(file.read())
# print(file.readline())
# print()




# import os
# print(os.getcwd())
#
# os.chdir(r"C:\Users\hp\Desktop\file handling folder")
# print(os.getcwd())

# file=open("file3feb.txt","x")
"""
file=open("file3feb.txt")
print(file.readable())
print(file.writable())
print(file.name)
print(file.mode)
file.close()
print(file.closed)

"""



# WRITE --> "w" mode


"""
file=open("file3feb.txt","w")
print(file.write("Good Morning"))
print(file.write("python morning batch"))
print(file.writelines(["python\n","webtech\n","sql\n","pyspark"]))
os.popen("file3feb.txt")

"""


# append --> "a" mode

"""
file=open("file3feb25.txt","a")
print(file.write("Good Morning"))
print(file.write("python morning batch"))
print(file.writelines(["python\n","webtech\n","sql\n","pyspark"]))
os.popen("file3feb.txt")

"""

"""
file=open("file3feb25.txt")
print(file.readlines())
print(file.tell())
print(file.seek(2))
print(file.readlines())
print(file.tell())
print(file.seek(0))
print(file.readlines())

"""

# with contextmanager

# to create a file
"""
with open("T20.txt","x") as file:
    ...

"""

"""
with open("T20.txt","w") as file:
    # print(file.write("newfile data"))
    print(file.writelines(["one\n","two\n","three"]))
os.popen("T20.txt")

"""


"""
with open("1day.txt","a") as file:
    print(file.write("newfile data"))
    print(file.writelines(["one\n","two\n","three"]))
os.popen("1day.txt")
"""

# using "r" mode:

"""
with open("1day.txt","r") as file:
    print(file.read())
    print(file.readline())
    print(file.readlines())
    print(file.read(10))
os.popen("1day.txt")

"""























# csv file


import os
print(os.getcwd())

os.chdir(r"C:\Users\hp\Desktop\file handling folder")
print(os.getcwd())

"""
with open("bike.csv","w",newline="") as file:
    data=csv.writer(file)
    data.writerow(["stud_name","stud_details","stud_clgname"])
    data.writerow(["Ravi","cs branch","PDA clg"])
    data .writerows([["sonu","civil","98%"],["sindhu","IT","78%"],["vinay","ME","85%"]])

os.popen("bike.csv")

"""



# dictwriter :

"""
with open("BMW.csv","w",newline="") as file:
    data=csv.DictWriter(file,["stud_name","stud_details","stud_clgname"])
    data.writeheader()
    # data.writerow({"stud_name":"mahii","stud_details":"Pune","stud_clgname":"mumbai"})
    data.writerows([{"stud_name":"mahii","stud_details":"Pune","stud_clgname":"modern clg"},{"stud_name":"raj","stud_details":"mumbai","stud_clgname":" xyz clg"}])
os.popen("BMW.csv")

"""


#  READING INTO THE CSV FILE :

"""

with open("bike.csv") as file:
    data=csv.reader(file)
    print(data)         # object address :
    print(list(data))   # typecast :
    for i in data:
        print(i)          # looping

os.popen("bike.csv")

"""


# DictReader :

