def grey_value(array):
    tot = 0
    for x in range(0,len(array)):
        for y in range(0,len(array[x])):
            tot = tot + array[x][y]
    return tot/((len(array))*len(array[x]))