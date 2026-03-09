import pandas as pd

# 1: Creating HR dictionary using dictionary
HR_Data=pd.DataFrame({"EMP_ID":[101,102,103,104,105],
                      "Name":["Alice","Bob","Charlie","David","Eve"],
                      "Department":["HR","Finance","IT","HR","Finance"],
                      "Salary":[50000,60000,55000,52000,58000],
                      "Experience":[3,5,2,4,6]})
# print(HR_Data)
'''
   EMP_ID     Name Department  Salary  Experience
0     101    Alice       HR   50000           3
1     102      Bob  Finance   60000           5
2     103  Charlie       IT   55000           2
3     104    David       HR   52000           4
4     105      Eve  Finance   58000           6
'''

# 2 : Create a DataFrame of only EmpID and  salary using list

# data=pd.DataFrame([(101,50000),(102,60000),(103,55000),(104,52000),(105,58000)],columns=["EMP_ID","SALARY"])
# print(data)
'''
   EMP_ID  SALARY
0     101   50000
1     102   60000
2     103   55000
3     104   52000
4     105   58000
'''


# 3 : Create an empty dataframe and then add name,salary and department columns manually

Empty_DF=pd.DataFrame()
# print(Empty_DF)
'''
Empty DataFrame
Columns: []
Index: []
'''

# print(Empty_DF.assign(Name=["Alice","Bob","Charlie","David","Eve"],Salary=[50000,60000,55000,52000,58000]))
'''
    Name  Salary
0    Alice   50000
1      Bob   60000
2  Charlie   55000
3    David   52000
4      Eve   58000

'''

# 4 : Create a dataframe using list of  dictionary that includess name salary and experiance

data=pd.DataFrame([{"Name":"Alice","Salary":50000,"Experience":3},
                   {"Name":"Bob","Salary":60000,"Experience":5},
                   {"Name":"Charlie","Salary":55000,"Experience":2},
                   {"Name":"David","Salary":52000,"Experience":4},
                   {"Name":"Eve","Salary":58000,"Experience":6}])
# print(data)
'''
      Name  Salary  Experience
0    Alice   50000           3
1      Bob   60000           5
2  Charlie   55000           2
3    David   52000           4
4      Eve   58000           6

'''


# 5 : create dataframe using custom column names --> ID,Employee_Name,Role,pay

HR_Data=pd.DataFrame({"EMP_ID":[101,102,103,104,105],
                      "Name":["Alice","Bob","Charlie","David","Eve"],
                      "Department":["HR","Finance","IT","HR","Finance"],
                      "Salary":[50000,60000,55000,52000,58000],
                      "Experience":[3,5,2,4,6]})

# print(HR_Data.rename(columns={"EMP_ID":"ID","Name":"Employee_Name","Department":"Role","Salary":"Pay"}))
'''
    ID Employee_Name     Role    Pay  Experience
0  101         Alice       HR  50000           3
1  102           Bob  Finance  60000           5
2  103       Charlie       IT  55000           2
3  104         David       HR  52000           4
4  105           Eve  Finance  58000           6
'''


# 6 : Print the number of rows and columns in the HRDataframe
# print(HR_Data.shape)    # (5, 5)


# 7 : Displaythe number of elements in the DF
# print(HR_Data.size)   # 25


# 8: Show all columns and their coersponding data types
# print(HR_Data.dtypes)
'''
EMP_ID         int64
Name          object
Department    object
Salary         int64
Experience     int64
dtype: object
'''


# 9 : use info() and describe() to inspect structure and summary for numeric column
# print(HR_Data.info())
'''
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 5 entries, 0 to 4
Data columns (total 5 columns):
 #   Column      Non-Null Count  Dtype 
---  ------      --------------  ----- 
 0   EMP_ID      5 non-null      int64 
 1   Name        5 non-null      object
 2   Department  5 non-null      object
 3   Salary      5 non-null      int64 
 4   Experience  5 non-null      int64 
dtypes: int64(3), object(2)
memory usage: 332.0+ bytes
None
'''
print()

# print(HR_Data.describe())
'''
           EMP_ID        Salary  Experience
count    5.000000      5.000000    5.000000
mean   103.000000  55000.000000    4.000000
std      1.581139   4123.105626    1.581139
min    101.000000  50000.000000    2.000000
25%    102.000000  52000.000000    3.000000
50%    103.000000  55000.000000    4.000000
75%    104.000000  58000.000000    5.000000
max    105.000000  60000.000000    6.000000
'''


# 10 : Print dfs index and verify whether it is empty
# print(HR_Data.index)    # RangeIndex(start=0, stop=5, step=1)
# print()
# print(HR_Data.empty)    # False



# 11 : Show first 3 rows using head
# print(HR_Data.head(3))
'''
   EMP_ID     Name Department  Salary  Experience
0     101    Alice         HR   50000           3
1     102      Bob    Finance   60000           5
2     103  Charlie         IT   55000           2

'''



# 12 : show last 2 rows using tail()
# print(HR_Data.tail(2))
'''
   EMP_ID   Name Department  Salary  Experience
3     104  David         HR   52000           4
4     105    Eve    Finance   58000           6
'''


# 13 : Extract only values(not labels) from the DataFrame
# print(HR_Data.values)
'''
[[101 'Alice' 'HR' 50000 3]
 [102 'Bob' 'Finance' 60000 5]
 [103 'Charlie' 'IT' 55000 2]
 [104 'David' 'HR' 52000 4]
 [105 'Eve' 'Finance' 58000 6]]
'''



# 14 : Copy the Hr dataframe into  a new variable and rename it as a hr_backup

# HR_BackUp=HR_Data.copy()
# print(HR_BackUp)
'''
   EMP_ID     Name Department  Salary  Experience
0     101    Alice         HR   50000           3
1     102      Bob    Finance   60000           5
2     103  Charlie         IT   55000           2
3     104    David         HR   52000           4
4     105      Eve    Finance   58000           6
'''



# 15 : List out all the column names using columns
# print(HR_Data.columns)   # Index(['EMP_ID', 'Name', 'Department', 'Salary', 'Experience'], dtype='object')
# or
# print(HR_Data.columns.tolist())  # ['EMP_ID', 'Name', 'Department', 'Salary', 'Experience']



# 16 : Set EMP_ID as the index and print dataframe

# print(HR_Data.set_index("EMP_ID"))
'''
EMP_ID                                        
101       Alice         HR   50000           3
102         Bob    Finance   60000           5
103     Charlie         IT   55000           2
104       David         HR   52000           4
105         Eve    Finance   58000           6
'''



# 17 : Reset the index of dataframe after it was changed in the previous dataframe
# print(HR_Data.reset_index())
'''
   index  EMP_ID     Name Department  Salary  Experience
0      0     101    Alice         HR   50000           3
1      1     102      Bob    Finance   60000           5
2      2     103  Charlie         IT   55000           2
3      3     104    David         HR   52000           4
4      4     105      Eve    Finance   58000           6
'''



# 18 : USe sample(2) to randomly select 2 employees
# print(HR_Data.sample(2))
'''
   EMP_ID     Name Department  Salary  Experience
0     101    Alice         HR   50000           3
2     103  Charlie         IT   55000           2
'''


# 19 : USe shape(), ndim and size to explore the structure of the dataframe
'''
print(HR_Data.shape)   # (5, 5)
print()
print(HR_Data.ndim)    # 2
print()
print(HR_Data.size)    # 25
'''


# 20 : Check if the dataframe contains any null values using isnull().sum()
# print(HR_Data.isnull().sum())
'''
EMP_ID        0
Name          0
Department    0
Salary        0
Experience    0
dtype: int64
'''
print()