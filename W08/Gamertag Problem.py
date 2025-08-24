def make_gamertag(name):
    tmp = ""
    for i in range(0,len(name)):
        tmp = tmp+name[i]+"-"
        # name.insert(i,"-")
    return tmp
#print(make_gamertag('Alex'))