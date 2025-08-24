def maxby(intlist):
    
    if intlist == []:
        return (None, None)
    if len(intlist)==1:
        return (intlist[0], None)

    maxv = max(intlist)
    for index in range(0, len(intlist), 1):
        if intlist[index] == maxv:
            intlist.pop(index)
            break
    return (maxv, maxv-max(intlist))

# print(maxby([3, 4, 5, 7]))
# print(maxby([-1, 8, -3, 8]))