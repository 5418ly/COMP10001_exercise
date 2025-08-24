import re
def check_move(column, row):
    if re.search("[A-H]",str(column)) == None or len(column) != 1:
        return 'The position is not valid.'
    if re.search("[1-8]",str(row)) == None or len(str(row)) != 1:
        return 'The position is not valid.'
    return 'The piece is moved to {}.'.format(column+str(row))

# print(check_move('B', 4))