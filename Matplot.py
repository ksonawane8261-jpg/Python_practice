# import matplotlib.pyplot as plt
'''
x=[1,2,3,4,5,6]
y=[1,2,3,4,5,6]
plt.plot(x,y)
plt.show()
'''


# All properties 
"""
x=[1,2,3,4,5,6]
y=[1,2,3,4,5,6]
plt.plot(x,y,color="c",marker="*",mec="r",ms=20,mfc="y",ls="dotted",label="Line Chart")
plt.grid(color="c",lw=5)
# plt.grid(axis="X")
# plt.grid(axis="Y")
# plt.grid(axis="both")
plt.xlabel("X-axis",fontsize=20)
plt.ylabel("Y-axis",fontsize=20)
plt.title("Line Plot",fontsize=20)
plt.legend(loc="upper right",framealpha=1,shadow=True,fancybox=True)
plt.show()
"""


# using numpy
'''
import numpy as np
import matplotlib.pyplot as plt
a=np.arange(0,11)
print(a)    # [ 0  1  2  3  4  5  6  7  8  9 10]
b=a*2
print(b)    # [ 0  2  4  6  8 10 12 14 16 18 20]
plt.plot(a,b)
plt.show()
'''

"""
import numpy as np
import matplotlib.pyplot as plt
x=np.arange(0,11)
print(x)    # [ 0  1  2  3  4  5  6  7  8  9 10]
y=x*2
print(y)    # [ 0  2  4  6  8 10 12 14 16 18 20]
plt.plot(x,y,color="c",marker="*",mec="r",ms=20,mfc="y",ls="dotted",label="Line Chart")
plt.grid(color="c",lw=5)
# plt.grid(axis="X")
# plt.grid(axis="Y")
# plt.grid(axis="both")
plt.xlabel("X-axis",fontsize=20)
plt.ylabel("Y-axis",fontsize=20)
plt.title("Line Plot",fontsize=20)
plt.legend(loc="upper right",framealpha=1,shadow=True,fancybox=True)
plt.show()
"""
