a = {'name': 'Alice', 'age': 30, 'city': 'New York'}
# 访问字典中元素

# 1.a[key]
print(a['city'])

# 2 a.get(key)
print(a.get('city'))

# 3.两者区别 二者之间是有区别的．如果key不存在. d[key]报错d .get(key)可以指定默认值
# print(d['py'])# 报错
print(a.get('py'))# None
print(a.get('py' ,'不存在'))

# 字典的遍历
for i in a.items():
    print(i)# key=value组成的一个元素

# 使用for循环遍历时，分别获取key，value
for key,value in a.items():
    print(key,'------->',value)