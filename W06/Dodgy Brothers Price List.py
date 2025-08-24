def dodgy_inventorise(item):
    return "{:<6}{:>20}{:>10.2f}".format(item[0],str(item[1])[:20],item[2])

# print (dodgy_inventorise((1, "rust bucket car", 150000)))