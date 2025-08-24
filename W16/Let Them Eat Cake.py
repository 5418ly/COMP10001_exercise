CORRECT = '+int'
MESSAGES = {'float': 'Please enter a whole number',
            '+int': 'Have 10 pieces of cake.',
            '-int': '''Aren't you clever''',
            'mixed': 'To file a complaint, make an appointment.'}

def parse(request):
    # Write your code here.
    try:
        floatval=float(request)
    except ValueError:
        return {'float': False,'+int': False,'-int': False,'mixed': True}

    try:
        intval=int(request)
    except ValueError:
        return {'float': True,'+int': False,'-int': False,'mixed': False}

    if intval >= 0:
        return {'float': False,'+int': True,'-int': False,'mixed': False}
    if intval < 0:
        return {'float': False,'+int': False,'-int': True,'mixed': False}
    return {'float': False,'+int': False,'-int': False,'mixed': False}
    
def give_them_cake(request, parse):
    # Write your code here.
    rtype = parse(request)
    assert sum(value for value in rtype.values() if value) == 1
    if rtype[CORRECT]:
        return 'Have 10 pieces of cake.'
    for key in rtype:
        if rtype[key]:
            raise ValueError(MESSAGES[key])

# print(give_them_cake('2', parse))