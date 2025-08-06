s = {10, 21, 36, 19}

# 向集合添加元素
s.add(29)
print(s)

# 删除元素
s.remove(21)
print(s)

# 清空所有元素
s.clear()
print(s)

# 集合遍历操作
s1 = {4,9,8,5,66,32,47,89}
for i in s1:
    print(i)

# 使用enumerate
for i,j in enumerate(s1):
    print(i,'--->',j)

# 生成式
s2 = {i for i in range(1,20) }
print(s2)

s3 = {i for i in range(1,20) if i%2==0}
print(s3)