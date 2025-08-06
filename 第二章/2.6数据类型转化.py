# x = int(5)      # x 是 5
# y = int("10")   # y 是 10
# z = int(14.5)   # z 是 14，小数部分被截断
# n = 5
# m=6
# q = x/y
# p = n/m
# print(x,type(x))    #输出x的值，输出x的类型
# print(y,type(y))
# print(z,type(z))
# print(float(z))     #int转为float类型
# print(q,type(q))    #默认为计算后类型
# print(p,type(p))
# print(int(q))     #float转为int类型
# print(int(p))


# print('10'+'11')
# print(int('10')+int('11'))
# print(ord('吴'))     #查看吴在uncode里对应的整数值
# print(chr(21556))    #查看21556在uncode表里对应的字符
# print('十进制转为十六进制',hex(21556))
# print('十进制转为八进制',oct(21556))
# print('十进制转为二进制',bin(21556))

# s ='2+2'        #字符串变量s
# print(s,type(s))
# x = eval(s)
# print(x,type(x))
# result = eval("1 + 1")      #使用eval函数去掉1+1字符串左右的引号
# print(result)  # 输出: 2


age=input('请输入你的年龄：')
print(age,type(age))

age=eval(input('再次请输入你的年龄：'))
print(age,type(age))
tz=eval(input('请输入你的体重：'))
print(tz,type(tz))

hello = '世界您好！'
print(hello)
print(eval('hello'))