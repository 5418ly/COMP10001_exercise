def mode(args):
    
    
    tally = {}
    for word in args:
        if word in tally:
            tally[word] += 1
        else:
            tally[word] = 1

    ratelist=[]
    for word in tally:
        ratelist.append(tally[word])
    maxf = max(ratelist)
    
    res = []
    for word in tally:
        if tally[word] == maxf:
            res.append(word)
    res.sort()
    return res

# print(mode([2, 0, 1, 0, 2]))