def longest_word(my_list):
    
    if not my_list:
        return None
    if len(my_list) == 1:
        return my_list[0]
    
    prv = longest_word(my_list[len(my_list)//2:])
    nxt = longest_word(my_list[:len(my_list)//2])
    if len(prv) > len(nxt):
        return prv
    else:
        return nxt
    
# print(longest_word(['recursion', 'is', 'outrageously', 'fun']))