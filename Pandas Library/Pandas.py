""" Some days, tea and a quiet screen are all the therapy we need.’” """

"""
import pandas as pd
print(pd.__version__)

# Creating pandas series
x=[10,20,30,10,40,50,40]
y=pd.Series(x)
print(y)

# To change the index number if we want to change index number to alphabet then we use index parameter

# 1 : index --> property
x=[10,20,30,10,40,50,30]
y=pd.Series(x,index=['a','b','c','d','e','f','g'])
print(y)


# 2 : name --> property
# If we want to give any name to a column we use name property
x=[10,20,30,10,40,50,30]
y=pd.Series(x,index=['a','b','c','d','e','f','g'],name="First Day")
print(y)


x=[10,20,30,10,40,50,40,None,None]
y=pd.Series(x,index=['a','b','c','d','e','f','g','h','i'],name="First Day")
print(y)

# some properties and function used in pandas

# 1 : size --> size will give the Total elements present in series
print(y.size)       # 7

# 2 : shape  ---> shape will give the output in tuple which shows number of rows present in series
print(y.shape)     # (7,)

# 3 : index   ---> index will return the index of the series
print(y.index)     # Index(['a', 'b', 'c', 'd', 'e', 'f', 'g'], dtype='object')

# 4 : ndim  --> ndim will return the dimension of the series --> it will be 1 series is 1D array
print(y.ndim)      # 1

# 5 : values --> values will return all the values in a series
print(y.values) # [10. 20. 30. 10. 40. 50. 40. nan nan]

# count() --> count method will return number of elements present in series or it will return non-null values
print(y.count())   # 7

# 6 : value_count()  --> value_count() will return count of each element how many time that element present in series it will give the count
print(y.value_counts())
'''
First Day
10    2
30    2
20    1
40    1
50    1
Name: count, dtype: int64
'''

# 7 : unique()  --> unique() method will return unique values from the series in list format
print(y.unique())   # [10 20 30 40 50]  / [10. 20. 30. 40. 50. nan]


# 8 : nunique()  --> nunique() will give the count of unique values it ignore the duplicate values
print(y.nunique())    # 5

# 9 : isnull() --> isnull() will detect missing values or NaN values --> It will return True at the place of NaN otherwise return False
print(y.isnull())
'''
a    False
b    False
c    False
d    False
e    False
f    False
g    False
h     True
i     True
Name: First Day, dtype: bool
'''

"""

"""
15 JULY 

1 : Head() --> act like top to bottom
    --> by default it will print top 5 rows
    --> otherwise we can pass no of rows we want to print
    --> syntax --> v_n.head() --> top 5 rows
    --> syntax 2--> v_n.head(no of rows)

2: tail() --> act like bottom to top
    --> by default it will print bottom 5 rows
    --> otherwise we can pass no of rows we want to print before
    --> syntax --> v_n.tail() --> bottom 5 rows in reverse order
    --> syntax 2--> v_n.tail(no of rows)

3 : sample() : --> if we didnt mention any row it will throw randomly any 1 1 row --we cant predict which row it will return
    --> how many rows we want we can mention 
    --> syntax --> v_n.sample()
    --> syntax --> v_n.sample(no_of_rows)
    
    
# 4 : describe() : It will give all details  --> result in statistic format 
#     ---> v_n.describe()
    
    
5 : info()  --> information of complete column --> result in  range format
    --> v_n.info()

6 sum() : addition
  --> v_n.sum()

"""



'''
import pandas as pd
x=[1,2,3,4,5,None,6,7,8,9,10,11,12,13,None,13,1,2,3,45,67,45,100,None]
data=pd.Series(x,name='Data')
# print(data)

# 10 : head()--->634
'''
# print(data.head())   # by default give output for top 5 rows
# print(data.head(7))
'''

# 11 : tail()-->
'''
# print(data.tail())     # by default from bottom last 5 rows
# print(data.tail(3))
# '''

# 12: sample() -->if we didnt mention any row it will throw randomly any 1 1 row --we cant predict
'''
print(data.sample())   # it will give output for single row --> any any one of the row from column
print(data.sample(4))
'''

"""
# 13 : describe() --> : It will give statistic details for only numeric column --> if we want for character column then we have to mention
                  --> include='object'  --> or else if we want result for all columns then mention include='All' result in statistic format
print(data.describe())

# 14 : info()  --> information of complete column or series --> result in  range format
print(data.info())
"""

'''
# 15 : min() --> min() will return minimum value
# 16 : max() --> max() will return maximum value
# 17 : sum() --> sum() will return sum of values

print(data.min())   # 1.0
print(data.max())   # 100.0
print(data.sum())   # 367.0
'''

"""
import pandas as pd
x=[1,2,None,6,7,8,None,100,None]
data=pd.Series(x,name='Data')
# print(data)
"""
# 18 : dropna() --> To remove NaN spaces --> dropna()  --> if have blank spaces in column it will remove automatically
# print(data.dropna())
'''
0       1.0
1       2.0
2       3.0
3       4.0
4       5.0
6       6.0
7       7.0
8       8.0
9       9.0
10     10.0
11     11.0
12     12.0
13     13.0
15     13.0
16      1.0
17      2.0
18      3.0
19     45.0
20     67.0
21     45.0
22    100.0
Name: Data, dtype: float64
'''

# 19 : fillna() --> if we want to fetch any data in blanck spaces that time we use fillna()
# print(data.fillna("python"))
'''
0        1.0
1        2.0
2        3.0
3        4.0
4     python
5        6.0
6        7.0
7        8.0
8     python
9      100.0
10    python
Name: Data, dtype: object
'''

# 20 : replace() --> v_n.replace(old,new) --> is used to replace values
# print(data.replace(100,'1Lac'))
# print(data.replace(1,1000))
'''
0     1.0
1     2.0
2     NaN
3     6.0
4     7.0
5     8.0
6     NaN
7    1Lac
8     NaN
Name: Data, dtype: object

'''


# 21 : sort_values() --> By default it will sort values lower to bigger
"""
import pandas as pd
s=[12,34,78,1,3,0,10,21,56,100,24]
w=pd.Series(s)
# print(w)
"""
# print(w.sort_values())
'''
5       0
3       1
4       3
6      10
0      12
7      21
10     24
1      34
8      56
2      78
9     100
dtype: int64
'''



# 22 : sort_index() --> sort the values based on indexing
"""
s=[12,34,78,1,3,0,10,21,56,100,24]
w=pd.Series(s,index=[10,34,78,9,1,2,4,21,11,5,6])
"""
# print(w)
# print(w.sort_index())
'''
1       3
2       0
4      10
5     100
6      24
9       1
10     12
11     56
21     21
34     34
78     78
dtype: int64
'''


"""
# 23 : duplicated() --> if have any duplicate element in column or series --> it will give output --> True --> in boolean form
#                   --> always take 2nd occurrence of the element --> it will return True if the element is duplicate

z=[1,2,3,1,2,3,78,99,100,100]
d=pd.Series(z)
print(d)
# print(d.duplicated())
'''
0    False
1    False
2    False
3     True
4     True
5     True
6    False
7    False
8    False
9     True
dtype: bool
'''
"""



# 24 : drop_duplicates() --> to remove or drop the second occurrence of duplicated elements from the series
# print(d.drop_duplicates())
'''
0      1
1      2
2      3
6     78
7     99
8    100
dtype: int64
'''



"""
# 25 : indexing --> if we want to get particular element from the column
# 26 : slicing  --> if we want to get multiple elements from the column
z=[1,2,3,1,2,3,78,99,100,100]
d=pd.Series(z)
# print(d)
# print(d[1])   # 2  --> indexing
print()
# print(d[1:4:1])  # slicing
'''
1    2
2    3
3    1
dtype: int64
'''
# without slicing if we want to get multiple column elements --> we go for nested list --> if we want to get particular index element
# print(d[[2,4]])
# print(d[[6,8,9]])
'''
6     78
8    100
9    100
'''
"""


"""
# if we want to remove row from series --> there are 3 ways
# 27 : 1: drop() --> if we want to remove particular element or row from the column
z=[1,2,3,1,2,3,78,99,100,100]
d=pd.Series(z)
# print(d)
# print(d.drop([0]))   # remove oth row

'''
1      2
2      3
3      1
4      2
5      3
6     78
7     99
8    100
9    100
dtype: int64
'''

# print(d.drop([2,4,6,8]))
'''
0      1
1      2
3      1
5      3
7     99
9    100
dtype: int64
'''
# print()

# print(d.drop([0,1,2,3,4,5,6]))   # removing multiple rows
'''
7     99
8    100
9    100
dtype: int64
'''


# 28 : 2 : pop() --> If we want to remove particular row --> output will be removed element
# print(d.pop(6))     # 78
# print(d.pop())      # TypeError: Series.pop() missing 1 required positional argument: 'item'

# 29 : del -->
# del d[8]
# print(d)    # 8th row will be removed



# If we want to add row to existing column --> we use V_N['Key']:"Value" syntax
# d[10]="Series"    # at 10th index position series will get add
# print(d)
# d[11]="Pandas"
# print(d)
# d[3]="PD"
# print(d)
"""


"""
# 30 : concat() --> syntax --> v_n[index]=value

z=[1,2,3,1,2,3,78,99,100,100]
d=pd.Series(z)
# print(d)
# print()
t=["a","b","c","d"]
y=pd.Series(t)
# print(y)
# print()
# data=pd.concat([d,y]) # it will concat two series but index get mismatched means at the time of cancat 2nd series it will start index from 0 again
# data=pd.concat([d,y],ignore_index=True) # To avoid the index missmatch we go for the ignore_index parameter we have to set True
# print(data)
'''
0       1
1       2
2       3
3       1
4       2
5       3
6      78
7      99
8     100
9     100
10      a
11      b
12      c
13      d
dtype: object
'''
"""




# ***********************************     16 july   *******************************************

"""
DataFrames : 
--> if we want to create multiple columns
--> inbuilt class --> 1st letter should be uppercase
--> table format
--> Both iterable length should be same 
--> syntax --> import pandas as pd
               n_v=pd.Dataframe(dictionary)    --> mandatory to pass dictionary data type
               print(n_v)   --> output will be table form of rows and columns
               
               key position --> with quotes
               value position --> without quotes
               
"""

'''
# Creating a DataFrame --> 
import pandas as pd
stud_name=["Rahul","Rohit","Sachin","Ram","Sony"]
sub_name=["Python","SQL","PowerBI","Web-Tech","Flask"]
Total_marks=[78,90,77,55,99]
details={"STUDENT":stud_name,"SUBJECT":sub_name,"TOTAL_MARKS":Total_marks}
data=pd.DataFrame(details)
print(data)

#  OR
print()

new_data=pd.DataFrame({"STUDENT_Name":["Rahul","Rohit","Sachin","Ram","Sony"],
                       "SUBJECT_Name":["Python","SQL","PowerBI","Web-Tech","Flask"],
                       "Total_Marks":[78,90,77,55,99]})
print(new_data)
'''




import pandas as pd
stud_name=["Rahul","Rohit","Sachin","Ram","Sony"]
sub_name=["Python","SQL","PowerBI","Web-Tech","Flask"]
Total_marks=[78,90,77,55,99]
details={"STUDENT":stud_name,"SUBJECT":sub_name,"TOTAL_MARKS":Total_marks}
data=pd.DataFrame(details)
# print(data)


# properties of dataframe --->
# 1 : shape --> return the shape of the dataframe in the form of tuple -->
#           --> in which first will the no of rows and 2nd will be the number of columns
# print(data.shape)          # (5, 3) --> (row, col)


# 2 : size --> size will give the count of total elements present in dataframe
# print(data.size)           # 15 --> no of elements present in ur table

# 3 : index --> index will give the output as IndexRange with start stop and step value
# print(data.index)          # RangeIndex(start=0, stop=5, step=1)


# 4 : columns --> columns will return the list of columns name present in dataframe including dtype
# print(data.columns)          # Index(['STUDENT', 'SUBJECT', 'TOTAL_MARKS'], dtype='object')

# 5 : dtype --> dtype will return the datatype of for all the columns
# print(data.dtypes)            # object , object --> only characters   int --> int64 --> whole table --> object type bcoz it will mix up of alphabet
                              # s and inegers
'''
STUDENT        object
SUBJECT        object
TOTAL_MARKS     int64
dtype: object
'''


# print(data.values)        # values will return values of all columns in nested list format all values will get
'''
[['Rahul' 'Python' 78]
 ['Rohit' 'SQL' 90]
 ['Sachin' 'PowerBI' 77]
 ['Ram' 'Web-Tech' 55]
 ['Sony' 'Flask' 99]]
'''


# fetch only single column :-->  to print only one or single character ---> v_n['column_name'] --> data['STUDENT'] ---> IF spelling  mistake ---> throw KeyError
# print(data['STUDENT'])
'''
0     Rahul
1     Rohit
2    Sachin
3       Ram
4      Sony
Name: STUDENT, dtype: object
'''
# If we want to Fetch multiple columns  then we go for nested list [[]] --> syntax --> v_n[['col1','col2','col3',...]]
# print(data[['STUDENT','TOTAL_MARKS']])
'''
  STUDENT  TOTAL_MARKS
0   Rahul           78
1   Rohit           90
2  Sachin           77
3     Ram           55
4    Sony           99
'''


# head() --> By default it will return top 5 rows --> if we want more rows we can mention
# print(data.head())
# print()
# print(data.head(3))


#  tail() --> by default it will return 5 rows from bottom --> if we want les or more rows we can mention or pass
# print(data.tail())
# print()
# print(data.tail(3))


# sample --> sample will throw any of thr row randomly from the dataframe--> one row at a time --> we cant predict the output
# print(data.sample())
# print()
# print(data.sample(2))   # if want particular number of rows then we can mention

#  describe :--> output --> always get the statistic output for number column --> pointing to number column

# print(data.describe())
#  if we want to consider character column that time we have to mention include property
# print(data.describe(include="object"))
# If we want to consider all character col + int col   --> give output for all columns
# print(data.describe(include="all"))
'''
       STUDENT SUBJECT  TOTAL_MARKS
count        5       5     5.000000
unique       5       5          NaN
top      Rahul  Python          NaN
freq         1       1          NaN
mean       NaN     NaN    79.800000
std        NaN     NaN    16.574076
min        NaN     NaN    55.000000
25%        NaN     NaN    77.000000
50%        NaN     NaN    78.000000
75%        NaN     NaN    90.000000
max        NaN     NaN    99.000000
'''

# info()--> know the info about table
# print(data.info())
'''
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 5 entries, 0 to 4
Data columns (total 3 columns):
 #   Column       Non-Null Count  Dtype 
---  ------       --------------  ----- 
 0   STUDENT      5 non-null      object
 1   SUBJECT      5 non-null      object
 2   TOTAL_MARKS  5 non-null      int64 
dtypes: int64(1), object(2)
memory usage: 252.0+ bytes
None
'''
# n=data.info()
# print(n)


# iterrows() --> if we want to print each person data separate separate
# print(data.iterrows())  # showing object address --> to avoid --> do typecast
# print(list(data.iterrows()))
"""
[(0, STUDENT         Rahul
SUBJECT        Python
TOTAL_MARKS        78
Name: 0, dtype: object), (1, STUDENT        Rohit
SUBJECT          SQL
TOTAL_MARKS       90
Name: 1, dtype: object), (2, STUDENT         Sachin
SUBJECT        PowerBI
TOTAL_MARKS         77
Name: 2, dtype: object), (3, STUDENT             Ram
SUBJECT        Web-Tech
TOTAL_MARKS          55
Name: 3, dtype: object), (4, STUDENT         Sony
SUBJECT        Flask
TOTAL_MARKS       99
Name: 4, dtype: object)]
"""

'''
for variable in itrable:
    statement
'''
# for i in data.iterrows():          # output in tuple
#     print(i)


# indexing and slicing
# print(data[2])
# print(data[0:3:1])
# print()
# print(data[0::2])




# **********************************    17 july    ***********************************

'''
Difference between loc and iloc

--> both are properties
--> loc --> n index included 
        --> It is based on labeled base indexing 
--> iloc -->  n index exclude
         --> It is based on integer based indexing

1st syntax : only rows
2nd syntax : row along with column
3rd syntax :
4th syntax : slicing along with particular single column
5th syntax : range/ slicing along with multiple columns values
6th syntax : slicing along with column range --> 
fetching multiple rows --> syntax : using nested list

'''
# in table if we want add rows or columns

"""
import pandas as pd
name=["Ravi","Ram","Mahii","Krishna","Mani","Kiran"]
sub=["Maths","Science","SQL","Python","PowerBi","Flask"]
score=[23,45,67,89,99,66]
clg=["PY","Q","j","Global","Spider","PYspider"]
details={"NAME":name,"SUBJECT":sub,"SCORE":score,"CLG":clg}
x=pd.DataFrame(details)
# print(x)
"""


# syntax 1 : dataframe.loc[row number] --> to get the details about only row
# print(x.loc[4])        # It will return the 4th row details
'''
NAME          Mani
SUBJECT    PowerBi
SCORE           99
Name: 4, dtype: object

'''

# syntax 2 : dataframe.loc[row_number,[column_name,,,,,]]   we use this syntax if we want row with particular column information
# print(x.loc[2,["SCORE"]])
'''
SCORE    67
Name: 2, dtype: object
'''
# print(x.loc[4,['NAME']])
'''
NAME    Mani
Name: 4, dtype: object
'''

# syntax 3 : dataframe.loc[start:stop]   We use this syntax to get the details of multiple rows
# print(x.loc[2:5:1])
'''
      NAME  SUBJECT  SCORE
2    Mahii      SQL     67
3  Krishna   Python     89
4     Mani  PowerBi     99
5    Kiran    Flask     66
'''

# syntax 4 : dataframe.loc[start:stop,[colname]] --> We use this this syntax to get multiple rows along with only single column details
# print(x.loc[3:5:1,'SUBJECT'])
'''
3     Python
4    PowerBi
5      Flask
Name: SUBJECT, dtype: object
'''
#syntax 5 : dataframe.loc[start:stop,[col1,col2,,,,,]]  --> if we want multiple rows details along with multiple columns
# print(x.loc[1:5:1,["NAME","SCORE"]])
'''
      NAME  SCORE
1      Ram     45
2    Mahii     67
3  Krishna     89
4     Mani     99
5    Kiran     66
'''


# syntax 6 : dataframe.loc[start:stop,["col_name1":"col_namen"]]  -> if we want multiples rows with all colomn details
# print(x.loc[1:6:1,"NAME":"CLG"])
'''
      NAME  SUBJECT  SCORE       CLG
1      Ram  Science     45         Q
2    Mahii      SQL     67         j
3  Krishna   Python     89    Global
4     Mani  PowerBi     99    Spider
5    Kiran    Flask     66  PYspider
'''


# ********************************    iloc properties   ************************************

# syntax 1 : DataFrame.iloc[Row_Num,Col_Num]
"""
print(x.iloc[5,3])      # output : PYspider   --> value from 5th rows and 3rd column
print()
print(x.iloc[2,3])     # output : j --> value of 2nd row and 3rd column
print(x.iloc[3,1])        # output : python
"""

# syntax 2 : DataFrame.iloc[row_start:row_stop,col_start:col:stop]

# print(x.iloc[0:3,0:3])     # --> it will give the output for 0 to 2 nd row and 0 to 2 columns 3 rd index foe rows and column get excluded
'''
    NAME  SUBJECT  SCORE
0   Ravi    Maths     23
1    Ram  Science     45
2  Mahii      SQL     67
'''
# print()
# print(x.iloc[1:4,2:3])    # output for 1 to 3rd row and only one col that is 2nd column
'''
   SCORE
1     45
2     67
3     89
'''
# Syntax : 3  DataFrame.iloc[start:stop,col_num]   --> if we want details of any particular column

# print(x.iloc[0:5:1,0])  # return output for 0 to 4 th rows for column 0 only
'''
0       Ravi
1        Ram
2      Mahii
3    Krishna
4       Mani
Name: NAME, dtype: object
'''
# print()
# print(x.iloc[1:4,2])
'''l
1    45
2    67
3    89
Name: SCORE, dtype: int64
'''


# Syntax 4 : dataframe.iloc[[row1,row2,,,,,,]]   --> If we want to get details for particular rows then we can mention row index in nested list
# print(x.iloc[[0,5,3,2]])
'''
      NAME SUBJECT  SCORE       CLG
0     Ravi   Maths     23        PY
5    Kiran   Flask     66  PYspider
3  Krishna  Python     89    Global
2    Mahii     SQL     67         j
'''


# **********************************   Handling Missing Data  *****************************

"""
import pandas as pd
data=pd.DataFrame({"X":[10,None,20,None,30,None],
                   "Y":[None,"A","B",None,"C",None],
                   "z":[100,700,None,700,None,800]})
"""

# print(data)
'''
      X     Y      z
0  10.0  None  100.0
1   NaN     A  700.0
2  20.0     B    NaN
3   NaN  None  700.0
4  30.0     C    NaN
5   NaN  None  800.0
'''

# print(data.dropna())   # dropna() --> dropna() will remove the complete row in which None value is present --> complete roew removed
'''
Empty DataFrame
Columns: [X, Y, z]
Index: []
'''

# fillna() --> fillna() method will replace the NaN value with specified value or string  --> #  if we want to fill particular value in the place of none
# print(data.fillna("*"))  # --> replacing none values only on arg accept
'''
      X  Y      z
0  10.0  *  100.0
1     *  A  700.0
2  20.0  B      *
3     *  *  700.0
4  30.0  C      *
5     *  *  800.0
'''

#  ffill() --> forword fill  --> above value will be replacing to None value
# print(data.ffill())    # ffill() means forward fill --> it will fill the exactly above value at the place of NaN --> act like top to bottom
'''
      X     Y      z
0  10.0  None  100.0
1  10.0     A  700.0
2  20.0     B  700.0
3  20.0     B  700.0
4  30.0     C  700.0
5  30.0     C  800.0
'''


# v_n.Bfill(x) --> Backword fill --> exactly below value of NaN replaced at the place of none value   --> act like bottom to top

# print(data.bfill())
'''
      X     Y      z
0  10.0     A  100.0
1  20.0     A  700.0
2  20.0     B  700.0
3  30.0     C  700.0
4  30.0     C  800.0
5   NaN  None  800.0
'''



#  isnull()
# print(data.isnull())     # If in table if the none value is present then at the place of none isnull() method will retrun True  otherwise if not none return False
'''
       X      Y      z
0  False   True  False
1   True  False  False
2  False  False   True
3   True   True  False
4  False  False   True
5   True   True  False
'''

# notnull() --> In table if the value is not-null then it will return True otherwise at place of NaN it will retrun False
# print(data.notnull())
'''
       X      Y      z
0   True  False   True
1  False   True   True
2   True   True  False
3  False  False   True
4   True   True  False
5  False  False   True
'''

# print(data.dropna())

# print(data.fillna("#"))

# print(data.ffill())

# print(data.bfill())


'''
Modification methods 
1 : insert()  --> 
2 : drop()    --> remove column    --> print(data.drop("X")--> error
3 : rename()  --> 
4 : replace() -->
5 : astype()  --> 
6 : assign()  --> 
'''


# print(data.drop("X"))  # get error we have to mention axis   --> 0 for rows and 1 for column
# print(data.drop("X",axis=1))    # it will drop the column "X"
'''
      Y      z
0  None  100.0
1     A  700.0
2     B    NaN
3  None  700.0
4     C    NaN
5  None  800.0
'''

# if we want to remove multiple columns we have to pass it in list[]--> put[] and  , and add
# print(data.drop(["X","Y"],axis=1))
'''
       z
0  100.0
1  700.0
2    NaN
3  700.0
4    NaN
5  800.0
'''

# print(data.drop([1,5,3]))  # we didnt mention axis so by default it will remove rows 1 and 5 and 3
'''
      X     Y      z
0  10.0  None  100.0
2  20.0     B    NaN
4  30.0     C    NaN
'''


# insert() --> in between we want to add one more column --> col name in quotes --> we cant add multiple columns at a time
# print(data.insert(1,"Q",[11,12,13,14,15,16])) # --> add the new col Q at 1th index position --> syntax--> v_n.insert(position,'col_name',[values])
# print(data)
'''
      X   Q     Y      z
0  10.0  11  None  100.0
1   NaN  12     A  700.0
2  20.0  13     B    NaN
3   NaN  14  None  700.0
4  30.0  15     C    NaN
5   NaN  16  None  800.0
'''
# if we want to add multiple columns  --> we go with assign() -->  col name not in quotes --> adding new columns at the end of the table
# print(data.assign(S=[1,2,3,4,5,6],S1=[11,12,13,14,15,16],S2=['a','b','c','d','e','f']))
'''
      X     Y      z  S  S1 S2
0  10.0  None  100.0  1  11  a
1   NaN     A  700.0  2  12  b
2  20.0     B    NaN  3  13  c
3   NaN  None  700.0  4  14  d
4  30.0     C    NaN  5  15  e
5   NaN  None  800.0  6  16  f
'''





# ************************   18 July     ***************************

"""
import pandas as pd
data=pd.DataFrame({"Information":["P"
                                  "ython","Java","Golang","C++"],
                   "Duration":["3Months","3.5Months","4Months","4.5Months"]})
"""

# print(data)
# print()



# rename()  -- --> syntax : v_n.rename(columns={"old_nm":"new_nm","old_nm":"new_nm",....) --> rename() will rename the names of column
# print(data.rename(columns={"Information":"Info","Duration":"DUE"}))
'''
    Info        DUE
0  Python    3Months
1    Java  3.5Months
2  Golang    4Months
3     C++  4.
'''

# print()

# index() --> to add index manually we use index parameter  --> syntax : v_n.rename(index={old1:new1,old2:new2,....})
# print(data.rename(index={0:100,1:10,2:20,3:300}))
'''
    Information   Duration
100      Python    3Months
10         Java  3.5Months
20       Golang    4Months
300         C++  4.5Months
'''

"""
data["Information"]=data["Information"].replace("Python","PY")
print(data)

#   Information   Duration
# 0          PY    3Months
# 1        Java  3.5Months
# 2      Golang    4Months
# 3         C++  4.5Months
"""


'''
data["Information"]=data["Information"].replace({"Python":"PY","Java":"J","Golang":"Go"})
print(data)
#  Information   Duration
# 0          PY    3Months
# 1           J  3.5Months
# 2          Go    4Months
# 3         C++  4.5Months
'''


"""
Name=["Prince","Praveen","Pavan","Arun","Avii"]
Age=[34,56,24,78,33]
Score=[67,89,35,88,77]
details={"NAME":Name,"AGE":Age,"SCORE":Score}
x=pd.DataFrame(details)
# print(x)
"""



'''
print(x.dtypes)
# NAME     object
# AGE       int64
# SCORE     int64
# dtype: object
'''

"""
print(x["AGE"])
# 0    34
# 1    56
# 2    24
# 3    78
# 4    33
"""


# print(x["AGE"].astype(complex))
'''
# 0    34.0+ 0.0j
# 1    56.0+ 0.0j
# 2    24.0+ 0.0j
# 3    78.0+ 0.0j
# 4    33.0+ 0.0j
'''
# print(x)


# print(x.sort_values(by="AGE",ascending=True))
"""
#       NAME  AGE  SCORE
# 2    Pavan   24     35
# 4     Avii   33     77
# 0   Prince   34     67
# 1  Praveen   56     89
# 3     Arun   78     88
"""


# print(x.sort_values(by="AGE",ascending=False))
'''
      NAME  AGE  SCORE
3     Arun   78     88
1  Praveen   56     89
0   Prince   34     67
4     Avii   33     77
2    Pavan   24     35
'''

# print(x.sort_index(axis=0))    # 0 means --> rows
"""
      NAME  AGE  SCORE
0   Prince   34     67
1  Praveen   56     89
2    Pavan   24     35
3     Arun   78     88
4     Avii   33     77
"""

# print()
# print(x.sort_index(axis=1))    # 1 means columns
"""
    AGE     NAME  SCORE
0   34   Prince     67
1   56  Praveen     89
2   24    Pavan     35
3   78     Arun     88
4   33     Avii     77
"""


'''
import pandas as pd
Name=["Prince","Praveen","Pavan","Arun","Avii"]
Score=[50,55,98,87,98]
details={"NAME":Name,"SCORE":Score}
x=pd.DataFrame(details)
# print(x)
'''



# x["TOTAL"]=x["SCORE"]+10
# print(x)
'''
     NAME  SCORE  TOTAL
0   Prince     50     60
1  Praveen     55     65
2    Pavan     98    108
3     Arun     87     97
4     Avii     98    108
'''

"""
x["Average"]=x["SCORE"].rank(method="average",ascending=True)
x["Min"]=x["SCORE"].rank(method="min",ascending=True)
"""
















# **************************  19 July   *******************************

# import pandas as pd
# data=["2025-07-19 11:43","2024-08-20 12:46","2022-09-21 10.30"]
# details={"D_T":data}
# x=pd.DataFrame(details)
# print(x)
'''
                D_T
0  2025-07-19 11:43
1  2024-08-20 12:46
2  2022-09-21 10.30
'''

# print()
# print D_T column outside
# print(x["D_T"])

# x["D_T"] --> want to convet this table into datetime inbuilt
# x["D_T"]=pd.to_datetime(x["D_T"])
#  we want to separate columns for year month day hr minute



'''
import pandas as pd
Data=["2025-07-19 11:43","2024-08-20 12:46","2022-09-21 10.30"]
details={"D_T":Data}
x=pd.DataFrame(details)
x["D_T"]=pd.to_datetime(x["D_T"])
x["YEAR"]=x["D_T"].dt.year
x["MONTH"]=x["D_T"].dt.month
x["DAY"]=x["D_T"].dt.day
x["HOURE"]=x["D_T"].dt.hore
x["MINUTE"]=x["D_T"].dt.minute
x["Week_Day"]=x["D_T"].dt.weekday
x["Day_Name"]=x["D_T"].dt.day_name
'''


"""
import pandas as pd
name=["A","B","C","D","A","B"]
age=[45,56,33,59,45,56]

datails={"NAME":name,"AGE":age}
x=pd.DataFrame(details)
# print(x)
print()
print(x.duplicated(subset="NAME"))
print()
print(x[x.duplicated()])
"""





# *****************************  21 July  ***********************************

'''
# Merging Table in DataFrame --> if we want ot merge two tables in single 

concat() and join() are faster 

1 : concat() -->  used to merge two tables -> store multiple tables --> it will give result for mathed elements --> for unmatch it will give NAN

2 : merge()  --> By default it will act or work like inner join --> it will return only matching rows from both the tables

3 : join()   --> 

'''

import pandas as pd
"""
data1=pd.DataFrame({"ID":[1,2,3,4],"NAME":["A","B","C","D"]})
data2=pd.DataFrame({"ID":[3,4,5,6],"SCORE":[100,200,300,400]})
res=pd.concat([data1,data2])
# print(res)    # non matching --> it will return NaN
'''
   ID NAME  SCORE
0   1    A    NaN
1   2    B    NaN
2   3    C    NaN
3   4    D    NaN
0   3  NaN  100.0
1   4  NaN  200.0
2   5  NaN  300.0
3   6  NaN  400.0
'''
# another way -->
# res=pd.concat([data1,data2],axis=1)   # it will be storing in column format -->
# print(res)
'''
   ID NAME  ID  SCORE
0   1    A   3    100
1   2    B   4    200
2   3    C   5    300
3   4    D   6    400
'''

# res=pd.concat([data1,data2],axis=0)   #
# print(res)
'''
   ID NAME  SCORE
0   1    A    NaN
1   2    B    NaN
2   3    C    NaN
3   4    D    NaN
0   3  NaN  100.0
1   4  NaN  200.0
2   5  NaN  300.0
3   6  NaN  400.0
'''
"""


#  want to pass  ignore index
"""
data1=pd.DataFrame({"ID":[1,2,3,4],"NAME":["A","B","C","D"]})
data2=pd.DataFrame({"ID":[5,6]})
res=pd.concat([data1,data2],axis=0,ignore_index=True)   # ignore_index --> To match elements through serial wise
print(res)
'''
0   1    A
1   2    B
2   3    C
3   4    D
4   5  NaN
5   6  NaN
'''
"""

'''
data1=pd.DataFrame({"ID":[1,2,3,4],"NAME":["A","B","C","D"]})
data2=pd.DataFrame({"ID":[5,6]})
data3=pd.DataFrame({"MARKS":[23,45,67,89]})
'''

# res=pd.concat([data1,data3],axis=1)
# print(res)
'''
   ID NAME  MARKS
0   1    A     23
1   2    B     45
2   3    C     67
3   4    D     89
'''



# merge() -->
"""
data1=pd.DataFrame({"ID":[1,2,3,4],"NAME":["A","B","C","D"]})
data2=pd.DataFrame({"ID":[3,4,5,6],"SCORE":[10,20,30,40]})
res=pd.concat([data1,data2])
"""

# res=pd.merge(data1,data2,on="ID")  # return only matched rows --> act like inner join
# print(res)
'''
   ID NAME  SCORE
0   3    C     10
1   4    D     20
'''


# res=pd.merge(data1,data2,on="ID",how="inner")   # return only matched rows
# print(res)
'''
   ID NAME  SCORE
0   3    C     10
1   4    D     20
'''
# print()
# res=pd.merge(data1,data2,on="ID",how="outer")   # it will return matched as well as unmatched rows
# print(res)
'''
0   1    A    NaN
1   2    B    NaN
2   3    C   10.0
3   4    D   20.0
4   5  NaN   30.0
5   6  NaN   40.0
'''


# outer() join --> at LHS side we want to store emp_ID  and at RHS we want to store ID then we go for
#                 --> it is mandotory to mention how  if we are using left_on or right_on
"""
data1=pd.DataFrame({"EMP_ID":[11,12,13,14],"NAME":["A","B","C","D"]})
data2=pd.DataFrame({"ID":[3,4,5,6],"SCORE":[10,20,30,40]})
res=pd.merge(data1,data2,left_on="EMP_ID",right_on="ID",how="outer")
print(res)
"""

'''
    EMP_ID NAME   ID  SCORE
0     NaN  NaN  3.0   10.0
1     NaN  NaN  4.0   20.0
2     NaN  NaN  5.0   30.0
3     NaN  NaN  6.0   40.0
4    11.0    A  NaN    NaN
5    12.0    B  NaN    NaN
6    13.0    C  NaN    NaN
7    14.0    D  NaN    NaN
'''


"""
import pandas as pd
d1=pd.DataFrame({"SAL":[1000,3000,4000]},index=["x","y","z"])
d2=pd.DataFrame({"EMP_ID":["A12","B34","C56"]},index=["x","y","z"])
res=pd.merge(d1,d2,left_index=True,right_index=True)    #
print(res)
'''
    SAL EMP_ID
x  1000    A12
y  3000    B34
z  4000    C56
'''
"""


#

"""
import pandas as pd
d1=pd.DataFrame({"SAL":[1000,3000,4000]})
d2=pd.DataFrame({"EMP_ID":["A12","B34","C56"]})
res1=pd.merge(d1,d2,on="ID",how="outer")
print(res1)

res2=pd.merge(d1,d2,on="ID",how="inner")
print(res2)
res=pd.merge(d1,d2,how="cross")
print(res)
'''
    SAL EMP_ID
0  1000    A12
1  1000    B34
2  1000    C56
3  3000    A12
4  3000    B34
5  3000    C56
6  4000    A12
7  4000    B34
8  4000    C56
'''
"""


"""
import pandas as pd
x=pd.DataFrame({"DATA":["PY","Java",".net"],"SAL":[100000,500000,45000]})
y=pd.DataFrame({"DATA":["PY","Java",".net"],"SAL":[100000,500000,45000]})
"""
# res=pd.merge(x,y)
# print(res)
'''
   DATA     SAL
0    PY  100000
1  Java  500000
2  .net   45000
'''
# print()
# res=pd.merge(x,y,on="DATA",suffixes=("_olddata","_newdata"))    # if we want to seperate multiple name we use _(underscore) at suffixes --> it is parameter
# print(res)
'''
   DATA  SAL_olddata  SAL_newdata
0    PY       100000       100000
1  Java       500000       500000
2  .net        45000        45000
'''


# on ---> to match only single column   -> if we want to match multiple columns --> we go for on=["ID","Score"]] mention column name in []
# Whene ever we are using left_on or Right_on --> separatly it will create column in which side data is matching that side it will create new column
# when ever we are merging 2 tables --> to know  --> we use indicator parameter --> by default it is present as False--> to know  which side data is matching it will create seperate column

# res=pd.merge(x,y,left_on="EMP_ID",)




# join() -->
"""
data1=pd.DataFrame({"EMP_ID":[11,12,13,14],"NAME":["A","B","C","D"]})
data2=pd.DataFrame({"ID":[3,4,5,6],"SCORE":[10,20,30,40]})
res=data1.join(data2,how="inner")
"""

# print(res)
'''
   EMP_ID NAME  ID  SCORE
0      11    A   3     10
1      12    B   4     20
2      13    C   5     30
3      14    D   6     40
'''
# print()

# res1=data1.join(data2)
# print(res1)
'''
   EMP_ID NAME  ID  SCORE
0      11    A   3     10
1      12    B   4     20
2      13    C   5     30
3      14    D   6     40
'''









# **********************************      22 July    *************************************
"""
Group by : 
--> syntax : new_vn=old_vr.Groupby('col_name')['salary'].mean()
--> spliting the data and with the aggregation we get the output
--> If we are using direct group by --> it will show object address
--> without aggregation function it will return None

"""


'''
import pandas as pd
data=pd.DataFrame({"DEPT":["HR","IT","HR","IT","Account","Account"],
                   "EMP_Name":["Ravi","Mahii","Sony","Vikas","Rekha","Ram"],
                   "Salary":[1000,25000,15000,20000,35000,40000]})
'''

# print(data)
'''
      DEPT EMP_Name  Salary          
0       HR     Ravi    1000
1       IT    Mahii   25000
2       HR     Sony   15000
3       IT    Vikas   20000
4  Account    Rekha   35000
5  Account      Ram   40000
'''

# res=data.groupby("DEPT")
# print(res)     # <pandas.core.groupby.generic.DataFrameGroupBy object at 0x000001C25A2D2840>

# res=data.groupby("DEPT")["Salary"].mean()
# print(res)
'''
DEPT
Account    37500.0
HR          8000.0
IT         22500.0
Name: Salary, dtype: float64
'''

# res=data.groupby("DEPT")["Salary"].sum()
# print(res)
'''
DEPT
Account    75000
HR         16000
IT         45000
Name: Salary, dtype: int64
'''


# res=data.groupby("DEPT")["Salary"].min()
# print(res)
'''
DEPT
Account    35000
HR          1000
IT         20000
Name: Salary, dtype: int64
'''
print()

# res=data.groupby("DEPT")["Salary"].max()
# print(res)
'''
EPT
Account    40000
HR         15000
IT         25000
Name: Salary, dtype: int64
'''


# res=data.groupby("DEPT")["Salary"].first()
# print(res)
'''
DEPT
Account    35000
HR          1000
IT         25000
Name: Salary, dtype: int64
'''

# print()

# res=data.groupby("DEPT")["Salary"].last()
# print(res)
'''
DEPT
Account    40000
HR         15000
IT         20000
Name: Salary, dtype: int64
'''

# print()

# res=data.groupby("DEPT")["Salary"].unique()
# print(res)
'''
DEPT
Account    [35000, 40000]
HR          [1000, 15000]
IT         [25000, 20000]
Name: Salary, dtype: object
'''

# print()

# res=data.groupby("DEPT")["Salary"].nunique()
# print(res)
'''
DEPT
Account    2
HR         2
IT         2
Name: Salary, dtype: int64
'''

# print()

# res=data.groupby("DEPT")["Salary"].agg(["mean","sum","min","max"])   # if we want to apply all the operations ata time we use agg[]
# print(res)
'''
            mean    sum    min    max
DEPT                                 
Account  37500.0  75000  35000  40000
HR        8000.0  16000   1000  15000
IT       22500.0  45000  20000  25000
'''



# res=data.groupby("DEPT")["Salary"].agg(["mean","sum","min","max","count"])
# print(res)
'''
            mean    sum    min    max  count
DEPT                                        
Account  37500.0  75000  35000  40000      2
HR        8000.0  16000   1000  15000      2
IT       22500.0  45000  20000  25000      2
'''


"""
import pandas as pd
data=pd.DataFrame({"DEPT":["HR","IT","HR","IT","Account","Account"],
                   "EMP_Name":["Ravi","Mahii","Sony","Vikas","Rekha","Ram"],
                   "Salary":[1000,25000,15000,20000,35000,40000],
                   "Gender":["M","M","M","M","F","F"]})
"""
# print(data)

# res=data.groupby(["DEPT","Gender"])["Salary"].agg(["mean","sum","min","max","count","first","last"])
# print(res)
'''
                   mean    sum    min    max  count  first   last
DEPT    Gender                                                   
Account F       37500.0  75000  35000  40000      2  35000  40000
HR      M        8000.0  16000   1000  15000      2   1000  15000
IT      M       22500.0  45000  20000  25000      2  25000  20000
'''






# ***********************************    23 July    ********************************************

"""  **********************            Window Functions                ************************
Q : Difference between rolling and expanding

--> calculating row by row based on window size --->  bt mandatory to mention aggregate function 
--> 2 types
1 : Rolling   : Calculating row by row based on window size --->  bt mandatory to mention aggregate function 
2 : Expanding : It will calculate from beginning  --> It will wont check any property
               --> how ever we are moving forward it will consider previous data
"""


import pandas as pd

# x=pd.Series([10,20,30,40,50,60])
# print(x)

# y=x.rolling(window=3).mean()
# print(y)
'''
0     NaN
1     NaN
2    20.0
3    30.0
4    40.0
5    50.0
dtype: float64
'''

# y1=x.rolling(window=2).mean()
# print(y1)
'''
0     NaN
1    15.0
2    25.0
3    35.0
4    45.0
5    55.0
dtype: float64
'''

# y2=x.rolling(window=4).mean()
# print(y2)
'''
0     NaN
1     NaN
2     NaN
3    25.0
4    35.0
5    45.0
dtype: float64
'''




a=pd.Series([10,20,30,40,50,60])
# print(a)
# b=a.expanding().sum()
# print(b)
'''
0     10.0
1     30.0
2     60.0
3    100.0
4    150.0
5    210.0
dtype: float64
'''


s=pd.Series([111,222,333,444,555,666])
# print(s)

s1=s.rolling(window=3).max()
# print(s1)
'''
0      NaN
1      NaN
2    333.0
3    444.0
4    555.0
5    666.0
dtype: float64
'''

# s2=s.rolling(window=2).mean()
# print(s2)
'''
0      NaN
1      NaN
2    222.0
3    333.0
4    444.0
5    555.0
dtype: float64
'''

# s2=s.expanding().mean()
# print(s2)
'''
0    111.0
1    166.5
2    222.0
3    277.5
4    333.0
5    388.5
dtype: float64
'''


# s3=s.expanding().count()
# print(s3)
# print()
# s4=s.rolling(window=4).count()
# print(s4)
'''
0    NaN
1    NaN
2    NaN
3    4.0
4    4.0
5    4.0
dtype: float64
'''


# ******** Rolling and expanding for DataFrame

import  pandas as pd
x=pd.DataFrame({"Salary":[1000,2000,3000,4000,5000]})
# print(x)

x["Mean"]=x["Salary"].rolling(window=3).sum()
x["Sum_of_Data"]=x["Salary"].expanding().sum()
# print(x)
'''
  Salary     Mean  Sum_of_Data
0    1000      NaN       1000.0
1    2000      NaN       3000.0
2    3000   6000.0       6000.0
3    4000   9000.0      10000.0
4    5000  12000.0      15000.0
'''





"""  
        **********   Reshaping and Pivoting in Pandas   *******************
--> Wide verses Long format
wide Format --> Each variable has its own column
Long Format --> Variables are stored in a single column with multiple rows

pivot() --> converts long into wide format   --> cant do aggreagte function
        --> syntax : DataFrame.pivot(index,columns,values)


2nd syntax : 

pivot_table()
syntax : DataFrame.pivot_table(index,column,values,aggrefunction)




"""



data=pd.DataFrame({"Date":["2024-01","2022-04","2023-06","2019-03"],
                          "Name":["Ravi","Sushant","Gani","Vihan"],
                          "Salary":[30000,54000,38000,25000]})
# print(data)
# print(data.pivot(index="Date",columns="Salary",values="Name"))   # reshaping our table
'''
Salary   25000 30000 38000    54000
Date                               
2019-03  Vihan   NaN   NaN      NaN
2022-04    NaN   NaN   NaN  Sushant
2023-06    NaN   NaN  Gani      NaN
2024-01    NaN  Ravi   NaN      NaN
'''

# print(data.pivot(index="Date",columns="Salary"))   # reshaping our table
'''
          Name                     
Salary   25000 30000 38000    54000
Date                               
2019-03  Vihan   NaN   NaN      NaN
2022-04    NaN   NaN   NaN  Sushant
2023-06    NaN   NaN  Gani      NaN
2024-01    NaN  Ravi   NaN      NaN
'''


"""
2nd syntax : 

pivot_table()
syntax : DataFrame.pivot_table(index,column,values,aggrefunction)



"""


# print(data.pivot_table(index="Date",columns="Salary",values="Salary",aggfunc="sum"))
'''
Salary   25000 30000 38000    54000
Date                               
2019-03  Vihan   NaN   NaN      NaN
2022-04    NaN   NaN   NaN  Sushant
2023-06    NaN   NaN  Gani      NaN
2024-01    NaN  Ravi   NaN      NaN
'''

# x=data.pivot_table(index="Date",columns="Salary",values="Salary",aggfunc="sum")
# print(x)
'''
Salary   25000 30000 38000    54000
Date                               
2019-03  Vihan   NaN   NaN      NaN
2022-04    NaN   NaN   NaN  Sushant
2023-06    NaN   NaN  Gani      NaN
2024-01    NaN  Ravi   NaN      NaN
'''


# x=pd.DataFrame({"ID":[1,2,3,4],"Sal":[100,200,300,400]},index=["a","b","c","d"])
# print(x)
# print(x.stack())  # # Stack ---> column into rows format
# print()
# print(x.unstack())   # # unstack --> index position back into  column format

#  Transpo : -->  swaping of rows to column ans vise versa --> rows into column fornat and column into rows format
# print(x.T)
'''
       a    b    c    d
ID     1    2    3    4
Sal  100  200  300  400
'''


# melt() --> used to  acording to cone format we can change
# syntax : --> DataFrame.melt(df,id)