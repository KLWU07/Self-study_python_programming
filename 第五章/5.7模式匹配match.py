status = input('请输入：')
match status:
        case '400':
            print('操作失败')
        case '404':
            print('连接失败')
        case '408':
            print('重新再试一次')

