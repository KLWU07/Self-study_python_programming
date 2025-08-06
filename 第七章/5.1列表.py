# lis1 = ["apple", "banana", "cherry",'aa']
#
# lis2 = list("hello")  # ['h', 'e', 'l', 'l', 'o']
#
# print(lis1)
# print(lis2)
# print(lis2+lis1)
# print(lis2*5)
#
# print('W在lis1字符串中存在吗？：',('e' in lis1))
# print('w在lis1字符串中存在吗？：',('w' in lis1))
#
# # not in
# print('o在lis1字符串中不存在吗？：',('o' not in lis1))
# print('y在lis1字符串中不存在吗？：',('y' not in lis1))
#
# # 内置函数
# print('len()',len(lis1))
# print('max()',max(lis1))
# print('min()',min(lis1))
#
# # 序列对象的方法，使用序列的名称，打点调用
# print('lis1.index()',lis1.index('banana'))
# # 如果没有会直接报错
#
# print('lis1.count()',lis1.count('o'))


lis1 = ["apple", "banana", "cherry",'aa']
# 使用for循环遍历
for i in lis1:
    print(i)

# 使用for循环,range()函数，len()函数
for i in range(0,len(lis1)):
    print(i,'----->',lis1[i])

#enumearte()函数
for m,i in enumerate(lis1):
    print(m,i)# m是序号，不是索引

# 手动修改起始值
for m,i in enumerate(lis1,start=2):
    print(m,i)

for m,i in enumerate(lis1,2):# start字符可以省略不写
    print(m,i)
