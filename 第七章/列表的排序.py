# lst = ['hello', 'Word','hand','Python']# 字符串元素
#
# lst1 = [98,55,36,77,58,29]# 数值元素
# print('原列表:',lst1)
#
# # 排序，默认升序
# lst1.sort()# 排序是在原来列表的基础上进行，不会产生新的列表对象
# print('升序：',lst1)
#
# lst.sort()# 字符串排序，先排大写，再排小写，大写字母ASCLL码值小
# print(lst)
#
# # 排序，降序
# lst1.sort(reverse=True)
# print('降序：',lst1)
#
# lst.sort(reverse=True)# 先小写再大写
# print('降序：',lst)
#
# # 忽略大小写进行比较
# # 转成同大小写
# lst.sort(key=str.lower)# lower参数后不加括号
# print(lst)


lst = ['hello', 'Word','hand','Python']# 字符串元素
lst1 = [98,55,36,77,58,29]# 数值元素

# sorted生产新的对象
# 排序，升序
new_lst =sorted(lst)
new_lst1=sorted(lst1)
print('原列表：',lst)
print(new_lst)
print('原列表：',lst1)
print(new_lst1)
print('-------------------------------------')
# 排序，降序
desc_lst = sorted(new_lst,reverse=True)
desc_lst1= sorted(new_lst1,reverse=True)
print(desc_lst)
print(desc_lst1)