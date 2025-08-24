h=int(input("Enter triangle height: "))
for i in range(h,0,-1):
    print("{:<}".format("*"*i)+" "*(h-i)*2+"{:>}".format("*"*i))
for i in range(2,h+1):
    print("{:<}".format("*"*i)+" "*(h-i)*2+"{:>}".format("*"*i))