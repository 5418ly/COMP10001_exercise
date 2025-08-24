import re
def check_move(column, row):
    if re.search("[ABCDEFGHabcdefgh]",str(column)) == None or len(column) != 1:
        return 'The column value is not in the range a-h or A-H!'
    if re.search("[1-8]",str(row)) == None or len(str(row)) != 1:
        return 'The row value is not in the range 1 to 8!'
    return 'The piece is moved to {}{}.'.format(column.upper(),str(row))
'''
for x in ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']:
    for y in range(0,100):
        # print(check_move('b', 4))
        val = check_move(x,y)
        if val != 'The column value is not in the range a-h or A-H!' and val != 'The row value is not in the range 1 to 8!':
            print(val)
'''