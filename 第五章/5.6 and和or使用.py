# user_name = input('请输入用户名')
#
# psd = input('请输入用户密码')
#
# if user_name=='ysd' and psd=='99999999':
#     print('登陆成功')
# else:
#     print('登陆用户失败或者密码错误！')

score = eval(input('请输入您的成绩！'))
if score <0 or score >100:
    print('成绩无效')
else:
    print('您的成绩为：',score)