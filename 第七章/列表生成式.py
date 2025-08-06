# import  random
# lst = [i for i in range(1,11)]
# print(lst)
#
# lst3 = [i*i for i in range(1,11)]
# print(lst3)
#
# lst1 =[random.randint(1,100) for _ in range(10)]
# print(lst1)

# even_list = [i for i in range(20) if i % 2 == 0]
# print(even_list)
# # 输出: [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]


# # 二维列表创建
# lst =[
#     ['城市','环比','同比'],
#     ['北京',102,103],
#     ['深圳',104,504],
#     ['上海',100,39],
# ]
# print(lst)
#
# # 遍历二维列表使用双层for循环
# for row in lst:# 行
#     for i in row:# 列
#         print(i,end='\t\t')
#     print()# 换行

# 列表生成式生产一个4行5列的二维列表
lst2 =[[i for i in range(5)] for j in range(4)]
print(lst2)