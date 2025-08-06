# year = eval(input('请输入一个四位年份：'))
# if (year%4==0 and year%100!=0) or year%400==0:
#     print(year,'年是闰年')
# else:
#     print(year,'年是平年')

# 从键盘获取一个四位的整数年份
year = input("请输入一个四位的整数年份: ")

# 检查输入是否为四位的整数
if len(year) == 4 and year.isdigit():
    year = int(year)

    # 判断是否是闰年
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(f"{year}年是闰年。")
    else:
        print(f"{year}年不是闰年。")
else:
    print("输入无效，请输入一个四位的整数年份。")