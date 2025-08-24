def middle_words(lis):
    if len(lis)%2 == 0:
        mid = len(lis)/2
        return [lis[int(len(lis)/2-1)],lis[int(len(lis)/2)]]
    elif len(lis)%2 != 0:
        return [lis[int((len(lis)+0.5)/2)]]
        
        
#print( middle_words(['Mirror', 'Mirror', 'on', 'the', 'wall']))
#print(middle_words(['Baa', 'baa', 'black', 'sheep', 'have', 'you', 'any', 'wool']))
#print(len(['Mirror', 'Mirror', 'on', 'the', 'wall']))