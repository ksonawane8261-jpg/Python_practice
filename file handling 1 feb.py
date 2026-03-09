import csv
# OS : OS stands for  Operating  System -- It is a module
#    : To perform file operation or file handling we use methods which are present in OS module

import os

'''
1: getcwd() : stands for current working directory
            : It will give or return to the current location of the folder or file
            : syntax : os.getcwd()
'''
# print(os.getcwd())
# C:\Users\hp\PycharmProjects\pythonProject


"""
2 : chdir() : stands for change directory
            : chdir() is used to change the location or path from current location to specified location
            : and to check changed path or location we have to use again os.getcwd()
            : syntax : os.chdir(r"Path")
"""
# os.chdir(r'C:\Users\hp\Desktop\file handling folder')
# print(os.getcwd())
# C:\Users\hp\Desktop\file handling folder



'''
3 : mkdir() : stands for make directory
            : mkdir() is used to make or create any folder or file at specified location
            : It will throw error if we create a directory which is already exist
            : so if want to create multiple file or folders we have to comment previous one
            :syntax : os.mkdir("directory_name")
'''
# os.mkdir('morning batch')

# os.mkdir('first folder')

# os.mkdir('second folder')



"""
4 : rmdir() : stands for remove directory
            : It is used to remove only folder from the specified location
            : It will throw error if we try to remove a directory which is already removed
            : syntax : os.rmdir("directory_name")
"""
# os.rmdir('first folder')

# os.remove('file 1.txt')

# os.remove('file 3.txt')


'''
# 5 : rename() : rename() method is used to change the name of the file or rename the file name
#              : syntax : os.rename("Old_name", "New_name")
# '''
# os.rename('second folder','first folder')



"""
6 : popen() : this is used to open a file automatically
            : syntax : os.popen("file_name")

"""
# os.popen('file2.txt')



'''
7 : listdir() : stands for list directory
              : It will return list of files or folders present in a specified location
              : syntax : os.listdir()
'''
# print(os.listdir())
# ['file2.txt', 'first folder', 'last folder', 'morning batch']



"""
8 : remove(): remove() is used to remove only any kind of file from the specified location
            : we cant remove folder by using remove() method
            : syntax : os.remove("file_name")
"""
# os.remove('file2.txt')    # -----> we cant use remove() to remove folder... we use only for file to remove



'''
9 : os.path.exists() : It will return True if the specified path exists else It will return False
  : syntax : os.path.exists("path")
'''
# print(os.path.exists(r"C:\Users\hp\Desktop\file handling folder\first folder"))
# True

# print(os.path.exists(r"C:\Users\hp\Desktop\file handling folder\second.txt"))
# False





#  *********************************    FILE      ***************************
'''
FILE HANDLING : 
--> file handling allow us to store, retrieve and manage data permanently on a storage device
    like hard drive even after a program stops running
--> permanent data storage
--> Data sharing and Portability
--> Large data management
--> Record keeping
--> input and Output Operation 
--> Backup and Recovery

'''


"""
file : file is nothing but collection of data or group of information
--> Each file will ne identified by its own extension
--> example : document file, csv file, txt file, audio file, video file, mp3, apk file,zip file, image file
--> .txt , .xlsx , .csv, .py, .java, .png, ,mp3,
"""



# *********************** FILE OPERATIONS     ***************
'''
--> There are 4 file operations that are read / write / append / create file
--> For each file operation there is mode

1 : "r" --> "r" --> read -->  is a default mode of all the files
        --> means we can just only read the file but we cant write anything inside the file

2 : "w" --> "w" --> write mode is used to write anything inside the file
        --> It will override the data means it will remove the previous or old data and then add new data will be written

3 : "a" --> "a" --> append --> when we want to append something into an existing file then we go for append mode
        --> It will keep the old data and It will add new data in a file
.


4 : "x" --> create mode --> when we want to create a new file we use "x" mode





To perform any file operations .. we need to open a file -->
--> To open a file we use a method called open() method

# Opening a file in python there are 2 ways :

1 : without context manager : --> We have to closed the file manually
syntax : var_name = open("file_name","mode")

2 : with context manager : --> file will be closed automatically when it comes out of the block
syntax : with open("file_name","mode") as var_name:
            ...
'''



# 1 : Creating a file : To create a file we use open() method with "x" method

"""
import os
os .chdir("C:\\Users\hp\\Desktop\\file handling folder")

# creating a file without context manager
file=open("Sample.txt","x")

# creating docx file
file=open("dim.docx","x")

# creating a image file
file=open("pic.jpeg","x")
"""


# Creating a file with context manager

# with open("demo.txt","x") as file:
#     pass




'''
2 : Reading a file :

--> To read a file we use open() method with "r" mode and writing "r"  mode is optional
    because default mode of open() method will be "r"
--> To get the content from the file we have 4 ways

1 : File object : Here we need to type cast or run for loop to get the correct output
syntax : file_object=open("file_name","r")


2 : read() : Read()  will read the complete file and written output in string format
syntax : file_object.read()

3 : readline() : It will read only first line from the file It will return only first line as a output
syntax : file.object.readline()

4 : readlines() : IT will read or return complete file and return output in list format
each line is an individual element of the list
syntax : file.object.readlines()

'''


# ****************    Without Context Manager   *******************

import os
print(os.getcwd())
os.chdir(r"C:\Users\hp\Desktop\file handling folder")
print(os.getcwd())


# 1 : Example on ----> File object :

'''
file=open('sample.txt','r')
print(file)
# <_io.TextIOWrapper name='sample.txt' mode='r' encoding='cp1252'>
# converting file object to list
print(list(file))
# ['day without class a day is best day\n', 'guys be interactive\n', 'tomato is to costly\n', 'same house and husband boring.\n']
# run for loop
for i in file:
    print(i.rstrip('\n'))
# day without class a day is best day
# guys be interactive
# tomato is to costly
# same house and husband boring.
'''


# 2 : Example on --> read() method
'''
file=open("sample.txt",'r')
print(file.read())
# day without class a day is best day
# guys be interactive
# tomato is to costly
# same house and husband boring.
'''


# 3 : Example on --> readline()
'''
file= open("sample.txt")
print(file.readline())
# day without class a day is best day
'''



#  4 : Example on --> readlines()
'''
file=open("sample.txt")
print(file.readlines())  # output in list
# ['day without class a day is best day\n', 'guys be interactive\n', 'tomato is to costly\n', 'same house and husband boring.\n']
'''



"""
# *******************   Writing into a file    ***********************

--> To write into a file we use open method with "w" mode
--> In "w" mode It will always over ride on file 
--> if file is present then it will override the data
--> if we use "w" mode we will get always overridden data
--> If file is not present then It will create a file and write into a file

# To write into a file .. we have 2 methods

1 : write() : It will write single line into a file
 syntax :     file_object.write("value")
 
 2 : writelines() : It will write multiple lines into a file 
                    It will accept argument as an iterable
syntax :      file_object.writelines(iterable)

"""


# 1 : Example on writing into existing file using with context method
'''
with open("demo.txt","w") as file:
    file.write("Today is Tuesday")
'''

# 2 : Writing into not existing file
'''
with open("spam.txt","w") as file:
    file.write("Today is tuesday")
os.popen("demo.txt")
'''

# 3 : writing multiple lines into an existing file
'''
with open("demo.txt","w") as file:
    file.writelines(["hye\n", "Hello\n","How are you\n", " Bye\n"])
os.popen("demo.txt")
'''



""" 
# 4 : *************   Appending into a file   *******************

--> To write data into a file by keeping old data then we go for "a" mode
--> If it will keep old data and for the existing file itself only it will write and 
    there is no data loss
    
To append onto a file we use 2 methods : 

1 : write() : It will write single line into a file
syntax : file_object.write("value")

2 : writelines() : It will write multiple lines into a file
                   It will accept iterable as an argument
syntax : file_object.writelines(iterable)
"""

# 1 : Example on appending single line into existing file with context manager syntax
'''
with open("demo.txt","a") as file:
    file.write("Mahesh 77\n")
os.popen("demo.txt")
'''


# 2 : Example on appending multiple lines into existing file with context manager syntax
'''
with open("demo.txt","a") as file:
    file.writelines((["Lokesh 77\n", "Kumar 59\n", "Rum 99\n"]))
    
os.popen("demo.txt")
'''




'''
# ************************  CSV file   *****************************


--> csv stands for "Comma separated values"
--> when file consist of values separated with commas and need to convert it into excel
    then we go for csv format
--> To read and write csv files we should import csv module
--> row string : r --> to avoid special sequence
To read and write csv files we should import csv
 
******************   1 : reading csv file  *************

--> To read csv file we have 2 methods
1 : reader() : It will return output in list format
syntax : from csv import *
         with open("file_name") as file_object:
            data=csv.reader(file_object)
            


2 : DictReader() : It will give output in dictionary format
                    header will become key and cell will become value
syntax : from csv import *
         with open("file_name")as file_object:
            data=csv.DictWriter(file_object)   

'''



"""
# 2 : ********************   writing csv file  ****************

--> To write into csv file we use open() method with "w" mode
--> In csv file for writing there are 2 ways

1 : writer() : It will accept only iterables 
                When we are writing multiple rows , It will leave one line blank 
                to avoid this we use newline=
In writer() method, there are 2 ways:

1 : writerow() : It will write only single row
syntax : with open("file_name","w") as file_object:
            data=csv.writer(file_object)
            data.writerow(iterable)
            
            
2 : writerows() : It will write multiple rows
syntax : with open("file_name","w") as file_object:
            data=csv.Writer(file_object)
            data.writerows(iterable1,iterable2,...)
            
            
2 : DictWriter() : 
--> It will accept a dictionary as an argument 
--> First we need to declare the header in the dictwriter() method
--> To write we have 2 ways : 

1 : writerow() : It will write only single line or row
syntax : 
            with open("file_name","w")as file_object:
                data=DictWriter(file_object,[header1,header2,header3])
                data.header()
                data.writerow([{header1:value, "header2":value,"header3":value}])
                
                
2 : writerows() : It will write multiple rows
syntax : 
            with open("file_name","w",newline="")as file_object:
                data=DictWriter(file_object,[header1,header2,header3])
                data.header()
                data.writerows([{header1:value, "header2":value,"header3":value},
                {header1:value, "header2":value,"header3":value},
                {header1:value, "header2":value,"header3":value},....])
"""


# ********** Example on writer() method with writerow()
'''
with open("data1.csv","w")as file:
    data=csv.writer(file)
    data.writerow(["Kumar", "EEE", 78.23, 2019])
'''


# **************** Example on writer() method with writerows()
'''
with open("data1.csv","w")as file:
    data=csv.writer(file)
    data.writerow([["Kumar", "EEE", 78.23, 2019], ["Komal", "CS", 73, 2017],
                 ["Vimal", "IS", 58, 2020]])
'''


# Example of DictWriter() with writerow()
'''
with open("dada1.csv","w",newline="")as file:
    data=DictWriter(file, ['sname', 'branch', 'per', 'mob'])
    data.writeheader()
    data.writerow({'sname':'Hemi', 'branch':'ME', 'per':77, 'mob':67893456})
'''


# Example od DictWriter() with writerows()
'''
with open("dada1.csv","w",newline="")as file:
    data=DictWriter(file, ['sname', 'branch', 'per', 'mob'])
    data.writeheader()
    data.writerows([{'sname':'Hemi', 'branch':'ME', 'per':77, 'mob':67893456},
                   {'sname': 'Rami', 'branch': 'Civil', 'per': 87,'mob': 45678945},
                   {'sname': 'Pumi', 'branch': 'CS', 'per': 57, 'mob': 123456}])
'''




































# new batch m 32 class work
# import os
# print(os.getcwd())
# os.chdir(r"C:\Users\hp\Desktop\file handling folder")
# print(os.getcwd())


# import csv

'''
with open("day.csv","x")as file:
    pass
    
    
os.popen("day.csv")
'''

#  step 3:

"""
with open("day.csv","w",newline='') as file:
    new=csv.writer(file)
    # new.writerow(["PYspider","Deccan","Abhi"])
    # new.writerow(["xyz","abc","jhhg"])

    new.writerows([["ABC",100],["XYZ",400],["mno",500]])
os.popen("day.csv")
"""

'''
writerow() --> return single row --> []
writerows()--> return multiple rows --> [[],[],[],[]]
syntax : 
1 : with open("file_name","mode",newline='') as file_object:
            new_var_name=csv.writer(file_object)
            new_var_name.writerow([])
            new_var_name.writerows([[],[],[],[]])
'''

"""
DictWriter() : 
1 : writeheader() : --> title --> fieldname
1 : writerow() : --> single row --> ({field_name:value})
2 : writerows(): --> multiple rows --> ([{field_name:value},{field_name:value},{field_name:value},{field_name:value}])
syntax : 

with open("file_name.csv","mode",newline='') as file_object:
        new_var_name=csv.DictWriter(file_object,[field_name1,field_name2])
        new_var.writeheader()
        new_var_name.writerow({field_name:value})
        new_var_name.writerows([{field_name:value},{field_name:value},
                                {field_name:value},{field_name:value}]
"""

'''
import csv
with open("food.csv","w",newline='')as file:
    new=csv.DictWriter(file,["Food_Name","Price"])
    new.writeheader()
    new.writerow({"Food_Name":"Dosa","Price":60})
    new.writerows([{"Food_Name":"Fries","Price":80},{"Food_Name":"Dosa","Price":60},{"Food_Name":"Burger","Price":60},{"Food_Name":"Pizza","Price":110}])
os.popen("food.csv")
'''


'''
# Reading a csv file

syntax : with open("File_name.csv","mode") as file:
                new_var_name=csv.reader(file)
                # typecasting
                print(list(new_var_name))/use tuple
                # or looping
                for variable in new_var_name:
                    print(variable)
'''


"""
# Example : 
with open("day.csv","r") as file:
    new=csv.reader(file)
    # print(new)    # <_csv.reader object at 0x000001A68CA01B40>
    # print(list(new))  # [['PYspider', 'Deccan', 'Abhi'], []]
    # or
    for i in new:
        print(i)
"""


# 2 : dictreader() :



"""
import csv
with open("food.csv","w",newline='')as file:
    new=csv.DictReader(file)
    print(new)  # <csv.DictReader object at 0x000001108DE5ACF0>
    print(list(new))
"""






