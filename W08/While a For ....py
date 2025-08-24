# import the `randint` function
from random import randint

def luck_tester(lucky_number, max_rolls, die_size):
    i = int(0)
    while True:
        if i >= max_rolls +1:
            break
        if randint(1, die_size) == lucky_number:
            return 'Off to Mordor!'
        i = i+1
    
    '''
    for _draws in range(1, max_rolls + 1):
        # simulate the rolling of the die, and check whether it
        # is the provided lucky number
        if randint(1, die_size) == lucky_number:
            return 'Off to Mordor!'
    '''
    
    return 'Back to the Shire!'
