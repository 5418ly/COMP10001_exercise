def contains_element(l,n,i=0):
    if i > len(l)-1:
        return False
    if l[i] == n or contains_element(l,n,i+1):
        return True
    return False
# print(contains_element([1, 2, 3, 4, 5], 3))