# for i in range(1,10):
#     for j in range(1,i+1):
#         print(str(j)+'*'+str(i)+'='+str(i*j),end='\t')
#     print()

# 使用嵌套循环输出九九乘法表
for i in range(1, 10):  # 外层循环控制行数
    for j in range(1, i + 1):  # 内层循环控制每行的乘法运算次数
        print(f"{i}*{j}={i*j}", end="\t")  # 输出乘法表达式和结果，用制表符分隔
    print()  # 每行结束后换行