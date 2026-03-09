"""
            *************************             Numpy Library             *******************************

--> Numpy is a Numerical Python library
--> It is also called as package
--> To perform mathematical expressions we use numpy
--> If we want to work on array, vector ,matrix program we use numpy
-->Through Numpy we cant do data cleaning so for that we goe with pandas
--> difference between array and list

Array :
        --> The process of converting other datatype into array that time we use array
        --> Array its a in-built function comes under numpy

"""

import numpy as np
# print(np.__version__)


# x=np.array(([1,2,3,4,5]))
# print(x)          # [1 2 3 4 5]
# print(type(x))    #  <class 'numpy.ndarray'>




# To create 1D array
# w=[1,2,3,4,1+2j]
# k=np.array(w)
# print(k)   # [1.+0.j 2.+0.j 3.+0.j 4.+0.j 1.+2.j]


# To create empty array
# a=np.array([])
# print(a)   # []
# print(a.ndim)  # 2



# To create 2D array
# x1=np.array([[1,2,3],[4,5,6]])
# print(x1)
# print(x1.ndim)
'''
[[1 2 3]
 [4 5 6]]
2
'''

# reshape() : If we want to change the shape or structure of the array
#             --> reshape will convert multidimentional array to single dimension array

# x1=np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(x1)
# print()
# y=x1.reshape(-1)
# print(y)      # [1 2 3 4 5 6 7 8 9]

# e=np.array([1,2,3,4,5,5,6],ndmin=32)
# print(e)
''' [[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[1 2 3 4 5 5
                                6]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]
'''
# print()

# e1=np.array([1,2,3,4,5,5,6],ndmin=5)
# print(e1)
''' 
[[[[[1 2 3 4 5 5 6]]]]]
'''


# difference between range and arange 
# e=np.linspace(1,10)
# print(e)
'''
[ 1.          1.18367347  1.36734694  1.55102041  1.73469388  1.91836735
  2.10204082  2.28571429  2.46938776  2.65306122  2.83673469  3.02040816
  3.20408163  3.3877551   3.57142857  3.75510204  3.93877551  4.12244898
  4.30612245  4.48979592  4.67346939  4.85714286  5.04081633  5.2244898
  5.40816327  5.59183673  5.7755102   5.95918367  6.14285714  6.32653061
  6.51020408  6.69387755  6.87755102  7.06122449  7.24489796  7.42857143
  7.6122449   7.79591837  7.97959184  8.16326531  8.34693878  8.53061224
  8.71428571  8.89795918  9.08163265  9.26530612  9.44897959  9.63265306
  9.81632653 10.        ]
'''

 
e1=np.linspace(1,10,5)
print(e1)