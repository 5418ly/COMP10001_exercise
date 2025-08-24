var = input("What is your name? ")
var2 = ""
for i in range(1,len(var)+1):
    var2=var2+var[-i]
print("Well hello there, {}".format(var2))