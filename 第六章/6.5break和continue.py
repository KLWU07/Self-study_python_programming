# for i in range(1, 11):
#     if i == 5:
#         break  # 当 i 等于 5 时，终止循环
#     print(i)
#
# print("循环结束")

# for i in range(0,3):
#
#     user_name = input('请输入您的用户名：')
#     pwd = input('请输入您的密码：')
#     # 登陆判断 if  else
#     if user_name == 'wwl' and pwd == '66666666':
#         print('系统正在登录，请稍后')
#         break
#
#     else:
#         if i < 2:
#             print('用户名和密码不正确，您还有', 2 - i, '次机会')
#
# else:
#     print('对不起，三次均输入错误！')


for i in range(1, 11):
    if i % 2 == 0:
        continue  # 当 i 是偶数时，跳过当前迭代
    print(i)

print("循环结束")