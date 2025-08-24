def longest_word(my_list):
    
    if not my_list:
        return None
    if len(my_list) == 1:
        return my_list[0]
    
    rec = longest_word(my_list[1:])
    if len(my_list[0]) > len(rec):
        return my_list[0]
    else:
        return rec
    
print(longest_word(['recursion', 'is', 'outrageously', 'fun']))