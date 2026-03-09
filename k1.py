# random math datetime calender


# from komal import pal
# pal("level")
#
#
# from komal import add
# print(add(10,30))
#
# from komal import pal,add
# pal("level")
# add(20,30)
#
# from komal import pal as x
# x("madam")
from random import randint, choice, shuffle
from tabnanny import process_tokens

# import random                  # output in decimal
# print(random.random())
#
# import random as rd
# print(rd.random())

# print(randint(1,10))       # both included 1 as well as 10 showing result for 1 to 10

"""
import random as rd

print(rd.randint(1,7))                     # output in integer

print(rd.choice([1,2,3,4,5,6]))            # here we can use only sequence data type

print(rd.choice((11,"hii","hello","bye")))

print(rd.choice("python"))

"""


# HOW TO GENERATE OTP

#   * : include everything witch is present inside random module means randint choice and shuffle

from random import *

'''
def generate_otp():
    otp=" "
    for i in range(4):
        otp=otp+str(randint(0,9))
    print(otp)
generate_otp()

'''

"""

def check():
    otp=" "
    for i in range(2):
        otp=otp+str(randint(0,9))
    for i in range(2):
        otp=otp+chr(randint(65,90))
    for i in range(2):
        otp=otp+chr(randint(97,122))
    print(otp)
check()

"""


















# DATE TIME MODULE
# 25 oct 2024


"""

import datetime
# print(datetime.datetime.now())  # current time

x=datetime.datetime.now()
print(x)                   # current date and time

y=x.strftime("%Y")      # 2024
print(y)

y=x.strftime("%y")      # 24
print(y)

y2=x.strftime("%b")      # Oct
print(y2)

y3=x.strftime("%B")
print(y3)              # October

y4=x.strftime("%m")
print(y4)               # 10 th month

y5=x.strftime("%M")
print(y5)               # 07 : minutes

y6=x.strftime("%I")      # 05 time hrs    12 hrs time output
print(y6)

y7=x.strftime("%H")
print(y7)             # 17 : railway time 24 hrs time format

y8=x.strftime("%p")
print(y8)             # PM

y9=x.strftime("%S")
print(y9)

"""




# MATH  MODULE

"""
import math

print(math.cbrt(27))
print(math.sqrt(49))
print(math.ceil(1.5)) # round up with next number
print(math.ceil(3))
print(math.floor(453.8698494))
print(math.factorial(6))
print(math.fabs(-90))
print(math.fmod(2,3))
print(math.fsum([1,2,3,4]))    # we can pas only sequense
print(math.pi)

"""




# CALENDER MODULE

"""
import calendar
# print(calendar.calendar(2024))
print(calendar.month(2024,10))
print(calendar.isleap(2000))         # True
print(calendar.isleap(2025))        # False
print(calendar.day_name)            # <calendar._localized_day object at 0x00000221E6F3B710>
print(list(calendar.day_name))      # type cast : ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
print(list(calendar.month_name))    # ['', 'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


"""














