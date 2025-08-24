import re
var = input("Hit me: ")
if None != re.search("^comp",var) or None != re.match("^info",var):
    print("Computing ftw!")

elif None != re.search("omics$",var):
    print("Life science hippy!")

elif None != re.search("y$",var):
    print("Au naturel!")

else:
    print("Too new to keep up!")\
    
