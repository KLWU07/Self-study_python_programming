# #字符串的分隔
# e_mail='wwws@126.com'
# lst=e_mail.split('@')
# print("邮箱名: ",lst[0],'邮件服务器域名: ' ,lst[1])

# s1= "HelloWorld well"
# print(s1.count('o')) # o在字符串s1中出现了两次
# # 检索操作
# print(s1.find( 'o')) # o在字符串s1中首次出现的位置
# print(s1.find( 'p')) # -1，没有找到
#
# print(s1.index( 'o'))
# print(s1.index( 'p')) # ValueError: substring not found

# print( ' demo.py ' .endswith( '.py' )) # True
# print( 'text.txt'.endswith( '.txt')) # True
#
# print( " demo.py ".endswith( '.py' )) # True
# print('text.txt'.endswith( '.txt')) # True

# s='HelloWorld' # 字符串的替换
# new_s=s.replace('o', '你好',2)
# print(new_s)


# # 字符串在指定的宽度范围内居中
# print(s.center(20))
# print(s.center( 20, "*"))

# 去掉字符串左右的空格
# s='     Hello   World   '
# print(s.strip())
# print(s.lstrip())
# print(s.rstrip())#l

#去掉指定的字符
s3= 'dl-Helloworld'
print(s3.strip( 'ld')) # 与顺序无关
