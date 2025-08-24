def repeat_word_count(args, intarg):
    tally = {}
    for word in args.split():
        if word in tally:
            tally[word] += 1
        else:
            tally[word] = 1
    rlist=[]
    for word in tally:
        if tally[word] >= intarg:
            rlist.append(word)
    rlist.sort()
    return rlist
# print(repeat_word_count("how much wood could a wood chuck chuck", 1))
