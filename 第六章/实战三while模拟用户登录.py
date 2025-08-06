# (1)初始变量
i=0
while i<3: # (2)条件判断
    # (3)语句块
    user_name = input('请输入您的用户名：')
    pwd = input('请输入您的密码：')
    #登陆判断 if  else
    if user_name=='wwl' and pwd=='66666666':
        print('系统正在登录，请稍后')
        #需要改变循环变量，目的，退出循环
        i=8 # 与在第三行条件判断false推出while循环
    else:
        if i<2:
            print('用户名和密码不正确，您还有',2-i,'次机会')
        i+=1 # 改变变量
# 单分支判断
if i==3:
    print('对不起，三次均输入错误！')

