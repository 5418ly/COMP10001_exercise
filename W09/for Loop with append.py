def wordlist(string):
    returnval=[]
    for word in string.split():
        if word.isalnum():
            returnval.append(word)
        else:
            break
    return returnval
#print(wordlist("How much wood could a ** chuck"))