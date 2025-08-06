# pr = '浙江省'
# pr1 = '杭州市' #单引号
#
# ad = "浙江省"
# ad1 = "杭州市" #双引号
#
# ad2 = '''
#         浙江省
#         杭州市
# ''' #三单引号
#
# ad3 = """"
#         浙江省
#         杭州市
#         萧山区
# """ #三双引号
#
# print(pr)
# print(pr1)
# print(ad)
# print(ad1)
# print(ad2)
# print(ad3)

# print('浙江')
# print('欢迎您')
# print('北京\n欢迎您')
# print('北京\t欢迎您')
# print('bei\tji\tng')
# print('他说：\'我爱你\'')

s = 'Hello,World!'
print(s[0],s[-10])  # 输出: H  l
print('helloworld'[4])
print(s[7:12])  # 从7开始到12，不包括12 输出: World
print(s[-8:-2]) #反向递减
print(s[-3:])
print(s[:5])  # 默认从0开始 输出: Hello
print(s[7:])  # 默认到最后 输出: World!

# s1 = 'Hello, '
# s2 = 'World!'
# s3 = s1 + s2  # 结果为 'Hello, World!'
# print(s3)
# print(s2*5+5*s1)
# print(s2 in s3)
# print(s3 in s2)

# s = '  Hello, World!  '
# print(s.strip())  # 去除字符串两端的空格: Hello, World!
# print(s.upper())  # 转换为大写:  HELLO, WORLD!
# print(s.replace('World', 'Python'))  # 替换字符串中的子串:   Hello, Python!

# s2 = 'Hello,/‘“” '
# print(s2)