# 创建两个列表，分别表示up主和热度
name = ['HOPE', '孟焰', '沈焰' ,'kailo']
Popular_level = [3, 5, 1, 2, 9 ]

# 使用zip函数进行同步迭代
for n, p in zip(name, Popular_level):
    match n, p:
        case 'HOPE', 3:
            print('HOPE的热度为3')
        case '孟焰', 5:
            print('孟焰的热度为5')
        case '沈焰', 1:
            print('沈焰的热度为1')
        case 'lll', 0:
            print('没热度')
        case _:
            print('太高热')
