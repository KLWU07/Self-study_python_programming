# 1.使用花括号创建字典
a = {'name': 'Alice', 'age': 30, 'city': 'New York'}
print(a)

# 2.zi函数
l1 = [2,6,9,8,55]
l2 = ['a','e','r','k']
zipobj = zip(l1,l2)
# print(zipobj) # 输出为<zip object at 0x0000013BBF180680>
z2 = dict(zipobj)
print(z2)

# 3.使用 dict() 函数创建字典
b = dict(name='Bob', age=25, city='Los Angeles')
print(b)

t = (5,9,6,8,7)
print({t:10})

t1 = [5,9,6,8,7]
# print({t1:10}) # 报错

# 4字典序列操作
print('max:',max(a))
print('min:',min(a))
print('len:',len(a))

# 5.删除操作
del a
# print(a)# 报错
