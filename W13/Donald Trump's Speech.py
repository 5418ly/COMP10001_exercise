from collections import defaultdict

def count_lengths(args):
    # Your code here.
    tally = defaultdict(int)
    for word in args.split():
        tally[len(word)] += 1
    return tally

def top5_word_lengths(args):
    # Your code here.
    tally = count_lengths(args)
    ratelist=[]
    for word in tally:
        ratelist.append([word, tally[word]]) 
    ratelist.sort(key=lambda item: str(item[1]) + str(item[0]))
    ratelist.reverse()
    
    return [i[0] for i in ratelist[0: 5]]

# print(top5_word_lengths("one one was a racehorse two two was one too"))
# print(top5_word_lengths("the quick brown fox jumped over a lazy dog"))