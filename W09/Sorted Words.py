def sorted_words(li):
    remove_index = []
    for i in range(0,len(li)):
        if ''.join(sorted(li[i])) != li[i]:
            remove_index.append(i)
    remove_index.reverse()
    for elements in remove_index:
        li.pop(elements)
    li.sort()
    return li
                
#print(sorted_words(["bet", "abacus", "act", "celebration", "door"]))
#print(sorted_words(['apples', 'bananas', 'spam']))
#print(sorted_words(["aims", "Zip"]))