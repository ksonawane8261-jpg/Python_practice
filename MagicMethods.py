
# 1 : __getitem__
'''
class Point:
    def __init__(self,a,b):    # a--> 0  b-->1
        self.a=a
        self.b=b
    def __getitem__(self,index):    # item -->a==0   item-->b==1
        if index==0:      # 0==0 ---> True
            return self.a
        elif index==1:
            return self.b
        else:
            raise IndexError
p=Point(1,2)

print(p.__getitem__(0))  # object.__getitem__(position)
print(p.__getitem__(1))
# print(p.__getitem__(2))

'''


# 2 : __setitem__
'''
class Point:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def __setitem__(self, index, value):     # key=index
        if index==0:     # var_name[position]
            self.a=value # var_name[position]=value
        elif index==1:
            self.b=value
    def __getitem__(self, index):
        if index==0:
            return self.a
        elif index==1:
            return self.b
        else:
            raise IndexError
p=Point(10,20)
p.__setitem__(0,555)
p.__setitem__(1,1000).
+

print(p.__getitem__(0))
print(p.__getitem__(1))

'''



# 3 : __len__ , __contains__ , __delitem__
'''
class Data:
    def __init__(self,*args):
        self.list=[]
        for i in args:
            self.list.append(i)
    def __len__(self):
        return len(self.list)
    def __contains__(self, item):
        if item in self.list:
            return True
        else:
            return False
    def __getitem__(self, item):
        return self.list[item]
    def __setitem__(self, index, value):
        self.list[index]=value
    def __delitem__(self, index):
        del self.list[index]
d=Data(11,34,67,"hello","python",999,"selenium",[1,2,3,4])
print(d.list)
print(d.__len__())
print(d.__contains__(11))
print(d.__contains__(10))
print(d.__getitem__(5))
d.__setitem__(4,"sql")
print(d.list)
d.__delitem__(5)
print(d.list)

'''



