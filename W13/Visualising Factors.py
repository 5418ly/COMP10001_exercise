def frac(num):  
    maps = []
    for x in range(0, num):
        maps.append([])
        for y in range(0, num):
            maps[x].append([])
            
    for x in range(0, num):
        for y in range(0, num):
            if (x+1) % (y+1) == 0:
                maps[x][y]="* "
            else:
                maps[x][y]="- "
                
    for x in range(0, num):
        print("".join(maps[x]))
        
frac(int(input("Maximum number to factorise: ")))