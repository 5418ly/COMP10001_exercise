def allnum(strlist):
    i = 0
    allnum_strlist = []
    
    #for i in range(len(strlist)):
    for trash in strlist:
        #curr_str = strlist[i]
        curr_str = trash
        i = i+1
        if curr_str.isdigit():
            allnum_strlist.append(curr_str)
    return allnum_strlist
    '''
    while i < len(strlist):
        curr_str = strlist[i]
        if curr_str.isdigit():
            allnum_strlist.append(curr_str)
        i = i + 1
    return allnum_strlist
    '''
# print( allnum(["3", "-4", "5", "3.1416", "0xfff", "blerg!"]) )