import re
def check_move(string):
    # Length not equal to 2, End
    if len(string) != 2:
        return 'The position is not valid.'
    # Check Letter is Valid
    if re.search("^[ABCDEFGHabcdefgh]",str(string)) == None:
        return 'The column value is not in the range a-h or A-H!'
    # Check number is Valid
    if re.search("[1-8]$",str(string)) == None:
        return 'The row value is not in the range 1 to 8!'
    # Everything is Valid, good.
    return 'The piece is moved to {}{}.'.format(string[0].upper(),str(string[1]))
# print(check_move("B4"))