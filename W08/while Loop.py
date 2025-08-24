try:
    l1 =[input("Enter the number for 'num': "),input("Enter the number for 'N': ")]
    l2 = [int(l1[0]),int(l1[1])]
    if l2[0] <= 0 or l2[1] <= 0:
        raise Exception()
    for i in range(1,l2[1]+1):
        print("{} ** {} = {}".format(i,l2[0],i**l2[0] ))
except:
    print("Invalid input")