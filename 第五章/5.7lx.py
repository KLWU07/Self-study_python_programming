# 读取输入的一行字符串
input_str = input().strip()

# 初始化一个空字符串来存储结果
result = ""

# 遍历输入字符串的每个字符
for char in input_str:
    # 如果字符是数字，则将其添加到结果字符串中
    if char.isdigit():
        result += char

    # 输出结果
print(result)