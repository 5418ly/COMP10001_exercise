import re
var = input ("Question: ")

val=  float(re.search("[0-9][0-9].[0-9][0-9]",var).group()) / float(re.search("[0-9][0-9]",var).group()) 
# print(val)
# val=  val + round(val/0.01%1)
# print(val)
if None == re.search(".[0-9][0-9]",str(val)):
    val = str(val)+"0"
print("$"+str(val))
