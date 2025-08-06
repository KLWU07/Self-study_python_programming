# 直接{}创建集合
s = {10, 21, 36, 19}
print(s)

# 集合智能存储不可变量数据类型
# s1 = {[10,20,3], [5,6,9,8,5],[4,5,8,6,6]}
# print(s1)# 报错TypeError: unhashable type: 'list'

# 使用set()创建一个空集合
s2 = set()
print(s2,type(s2))# set() <class 'set'>

s3 = {}# 创建的是字典
print(s2,type(s3))# set() <class 'dict'>

s4 = set('dhjiweojasaa')
print(s4)

s5 = set([2,5,6,8,77,6,3,41,'edwee'])
print(s5)

s6 = set(range(1,20))
print(s6)

# 集合属于序列的一种
print('max:',max(s4))
print('min:',min(s4))
print('len:',len(s5))
print('yuwen在s4集合串中存在吗？：',(10 in s4))
print('d在s4集合中存在吗？：',(15 in s4))
print('o在s4集合中不存在吗？：',(12 not in s4))

# 集合的删除

del s5
# print(s5)# NameError: name 's5' is not defined. Did you mean: 's'?