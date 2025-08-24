import re
var=input("Enter a phrase: ")
if re.match("[aeiouAEIOU]",var) != None:
    var2="an "
else:
    var2="a "
print(var2+var)