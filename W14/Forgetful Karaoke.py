def top5_words(args):
    
    tally = {}
    for word in args.split():
        if word in tally:
            tally[word] += 1
        else:
            tally[word] = 1

    ratelist=[]
    for word in tally:
        ratelist.append([-tally[word], word])
    ratelist.sort(key=lambda item: item)
    
    return [i[1] for i in ratelist[0: 5]]

def approximate_song(args):
    with open(args, 'r') as fp:
        content = fp.read()
        return top5_words(content)[0]
        
# print(approximate_song('fakesong.txt'))
