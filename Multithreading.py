'''
import threading
print("The name of the thread is : ",threading.current_thread().name)    # MainThread
#  OR
print("The name of thread is : ",threading.current_thread().getName())   # MainThread
'''
from threading import Thread
from time import sleep

# Another way to import thread
"""
from threading import *
print("The name of the current thread : ",current_thread().name)   # MainThread
# or
print("The name of the thread is : ",current_thread().getName())   # MainThread
"""


# If we want to change thread name then we go for setName() and getName() methods
'''
from threading import *
print("The name of current thread is : ",current_thread().getName())   # The name of current thread is :  MainThread
current_thread().setName("PYTHON")
print("The name of current thread is : ",current_thread().getName())   # The name of current thread is :  PYTHON
'''


"""
The ways to create thread --> there are 3 ways
1 : Creating a thread without using any class
2 : Creating a thread with using class
3 : Creating a thread with extending thread class
"""


'''
# 1 : Creating a thread without using any class
# --> syntax : n_v=Thread(target=function_name)   --> function_name will be without ()

from threading import *
def demo():
    for i in range(5):
        print("Child Thread")
t=Thread(target=demo)
t.start()
for i in range(5):
    print("Main Thread")

"""
--> If we didnt mention start() --> it will wont give any output --> to get the output we have to start the thread
--> start() method is interlinked so whatever we mention after start() it will connect with start() and 
    get executed but we cant predict the output
"""

'''


"""
# 2 : Creating a thread with using class
from threading import *
class MyClass:
    def demo(self):
        for i in range(3):
            print("Main Thread")
m=MyClass()
t=Thread(target=m.demo())   # before function_name we have to write class object variable
t.start()
# output --> Main Thread
# Main Thread
# Main Thread
"""


'''
# 3 : Creating a thread with extending thread class --> in this ,it is mandatory to use run() method --> otherwise it wont work--> show blank space
#     --> run() method always point to start()

from threading import  *
class MyClass(Thread):
    def run(self):
        print("Main Thread")
m=MyClass()
m.start()
# Output --> Main Thread
'''



"""
ident --> it is nothing but the identification property
      --> return ID of the thread present inside the class 
      --> it is also changeble
      --> get the number of threads we use
"""


#################################  METHODS ###################################

'''
# To check how many threads are active or present in a class
# 1 : active_count() --> if we want ot know how many threads are active
#                      --> output in integer
from threading import *
def check():
    print(current_thread().name,"started")
    sleep(2)
    print(current_thread().name,"Ended")
print("Total number of active threads are : ",active_count())
t=Thread(target=check,name="Child Thread1")
t1=Thread(target=check,name="Child Thread2")
t2=Thread(target=check,name="Child Thread3")
t.start()
t1.start()
t2.start()
print("Total number of active threads are : ",active_count())
'''



# is_alive() --> output in the form of boolean
#              --> if thread is still active or alive --> True
#              --> if thread is not active or not alive --> False

"""
from threading import *
def Check():
    print(current_thread().name,"started")
    sleep(2)
    print(current_thread().name,"Ended")
    t=Thread(target=Check,name="C1")
    t1=Thread(target=Check,name="C2")
    t2=Thread(target=Check,name="C3")
    t3=Thread(target=Check,name="C4")
    t.start()
    t1.start()
    t2.start()
    t3.start()
    print(t.name,"Isalive",t.is_alive())
    print(t1.name,"Isalive",t1.is_alive())
    print(t2.name,"Isalive",t2.is_alive())
    print(t3.name,"Isalive",t3.is_alive())
    sleep(2)
    print(t.name, "Isalive", t.is_alive())
    print(t1.name, "Isalive", t1.is_alive())
    print(t2.name, "Isalive", t2.is_alive())
    print(t3.name, "Isalive", t3.is_alive())
"""





'''
# ********* join() ***********
--> In multithreading, join() method is use to pause the execution of thr current
    thread until the thread on which join() is called completes its execution
--> syntax : thread_name.join()
--> We use join() to ensure that one thread waits for another thread to finish before countinuing.
    This is useful when threads are depends on each other or when you want to ensure all threads are done before preceding
'''

"""
# join() example :
import threading
def display():
    print("Thread started")
    sleep(2)
    print("Thread Ended")
t=Thread(target=display)
t.start()
t.join()  # wait for thread t to complete
print("Main thread continues after child thread finishes")
# without join() main thread might finishes before child thread
"""



'''
from threading import *
def Check():
    for i in range(4):
        sleep(2)
        print("Child1")
t=Thread(target=Check)
t.start()
# t.join(2)
for i in range(4):
    print("Main1")
'''

# *****************  Daemon and non-daemon threads  ***************
"""
daemon Thread :
--> A daemon thread is a background thread that runs continuously to support other threads
    usually non-daemon or main thread
--> When all non-daemon threads finish, daemon threads are killed automatically
    they do not prevent the program from exiting
    
non-daemon Thread :
--> A non-daemon thread is a regular thread 
--> It block the program from exiting until it finishes its task
--> These are typically the threads you create for main operations



***********  Key Difference **********

1 : daemon thread works in background  where as non-daemon thread works on main task

2 :  daemon thread ends with main thread when  main thread ends where as non-daemon thread will not stop it keeps running until it finishes

3 : daemon thread will block the program from exiting where as non-daemon thread will not block program from exiting

4 : example use for daemon --> Garbage collector, logger, auto-sync
    example use for non-daemon --> file processing, data download 
"""

'''
from threading import *
print(current_thread().daemon)   # false

print(current_thread().isDaemon())  # False

# output always --> False
# If we want to make True --> setDaemon(True) ---> it will show RunTimeError
# Because --> once thread is active which is main thread so we cant set or active another thread
# So to avoid we have to active thread before starting
'''




"""
****************   Lock    ***************

Synchronization : 
--> when two or multiple threads are executed simulteniously
    because of that data consistancy happens to avoid this we go for 
    lock() , rlock() , semapher()
    
1 : lock() :
--> lock() is one of the class
--> syntax : new_var=lock()
--> It will hold the one thread at a time not multiple which is drawback
    otherwise it will move to deadlock
    Or
--> lock allow only one thread to enter  a critical section(code that accesses shared data) at a time
--> without lock : threads might interfere with each other , data may become inconsistent

loack methods :

1 : lock.acquire() --> It will lock the resource(waits if locked) 
                   --> give the conformation
                   
2 : lock.release() --> It will unlock the resource

always make sure that lock.release() is called
deadlock : deadlock can occure if multiple locks are acquired in wrong order
without acquire() we cant release() thread --> otherwise it will show RunTimeError


2 : rlock() : (Reentrant lock)

--> It is special type of lock in pythons threading module
--> It allow a thread to acquire the same lock multiple times, without blocking itself
--> But with r lock the same thread can safely acquire the lock multiple times and it must release it the same number of times
    

"""