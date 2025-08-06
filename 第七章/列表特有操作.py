lst = ['hello', 'word','hand','python']
print('原列表',lst,id(lst))

#增加操作
lst.append('matlab')
print('增加元素之后：',lst,id(lst))

#inser(index)在指定的index位置上插入元素x
lst.insert(1,'yuwen')
print(lst)

#列表元素的删除操作
lst.remove('word')
print('删除元素之后的列表;',lst,id(lst))

# 使用pop(index)根据索引将元素取出，然后再删除
print(lst.pop(1))
print(lst)

#清除列表中所有的元素clean
lst.clear()
print(lst,id(lst))

# 列表的反向
lst = ['hello', 'word','hand','python']
lst.reverse()
print(lst,id(lst))

# 列表的拷贝，将产生一个新的列表对象
lst1 = lst.copy()
print(lst1,id(lst1))

# 列表元素的修改操作
# 根据索引进行修改
lst[1] = 'math'
print(lst)
