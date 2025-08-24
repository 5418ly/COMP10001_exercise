def cycle(my_list):
    tmp=my_list.copy()
    tmp.append(tmp[0])
    tmp.pop(0)
    return tmp