a = {'name': 'Alice', 'age': 30, 'city': 'New York',1001:'李梅'}
print(a)

# 添加和修改
a['200'] = 1002 # 赋值
print(a)

# 获取字典中所有的key
key_s = a.keys()
print(key_s)# dict_keys(['name', 'age', 'city', 1001, '200'])
print(list(key_s))
print(tuple(key_s))

# 获取字典中所有values
value_s = a.values()
print(value_s)# dict_values(['Alice', 30, 'New York', '李梅', 1002])
print(list(value_s))
print(tuple(value_s))

# 将字典中数据转成key-value的形式，以元组的方式输出
lst = list(a.items())
print(lst)

lst1 = dict(lst)
print(lst1)

# 使用pop函数
print(a.pop('city'))
print(a)

print(a.pop('5666','不存在'))
print(a)

# 随机删除
print(a.popitem())
print(a)

# 清空所有元素
a.clear()
print(a)

# 测试空字典布尔类型
print(bool(a))