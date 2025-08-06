import random

a ={ i:random.randint(1,1000) for i in range(5)}
print(a)

# 创建两个列表
ls = [11,12,13,14,15,16]
ls1 = ['1001','1002','1003','1004','1005',1006]

a1 = {i:y for i,y in zip(ls,ls1)}
print(a1)