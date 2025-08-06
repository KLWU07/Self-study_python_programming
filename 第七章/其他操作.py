s = 'helloWorls'
print('W在s字符串中存在吗？：',('e' in s))
print('w在s字符串中存在吗？：',('w' in s))

# not in
print('o在s字符串中不存在吗？：',('o' not in s))
print('y在s字符串中不存在吗？：',('y' not in s))

# 内置函数
print('len()',len(s))
print('max()',max(s))
print('min()',min(s))

# 序列对象的方法，使用序列的名称，打点调用
print('s.index()',s.index('o'))
# 如果没有会直接报错

print('s.count()',s.count('o'))