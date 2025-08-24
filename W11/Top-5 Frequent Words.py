def top5_words(args):
    
    
    tally = {}
    for word in args.split():
        if word in tally:
            tally[word] += 1
        else:
            tally[word] = 1
    # print(tally)

    ratelist=[]
    for word in tally:
        ratelist.append([-tally[word], word])
    ratelist.sort()
    # print(ratelist)
    
    if len(ratelist) >= 5:
        maxf = 5
    else:
        maxf = len(ratelist)
    # print(maxf)
    
    res = []
    for i in range(0, maxf):
        res.append(ratelist[i][1])
    return res

# print(top5_words("one one was a racehorse two two was one too"))