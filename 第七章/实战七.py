# # 原始年份列表
# birth_years = [88, 89, 90, 98, 00, 99]
#
# # 转换年份列表
# converted_years = []
# for year in birth_years:
#     if year == 00:
#         converted_years.append(2000)
#     else:
#         converted_years.append(1900 + year)
#
# # 输出转换后的年份列表
# print("修改后列表：",converted_years)

# lis = [88, 89, 90, 98, 00, 99]
# print(lis)
# #遍历列表方式
# for i in  range(len(lis)):
#     if str(lis[i])!='0':
#         lis[i]='19'+str(lis[i]) # 拼接年份
#     else:
#         lis[i]='200'+str(lis[i])
# print('修改后的年份列表:',lis)

lis = [88, 89, 90, 98, 00, 99]
print(lis)

for i ,j in enumerate(lis):

    if str(j)!='0':
        lis[i]='19'+str(j) # 拼接年份
    else:
        lis[i]='200'+str(j)
print('修改后的年份列表:',lis)