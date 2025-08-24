import re
def dodgy_markup(val):
    val2 = str(val)
    if val%1 == 0:
        val2 = str(val)+".00"
    elif val%0.1 == 0:
        val2 = str(val)+"0"  
    val3 = str ( round(val*12*1.1,2) )

    if round(round(val*12*1.1,2)%1,1) == 0:
        val3 = str ( round(val*12*1.1,2) )+".00"
    elif len(str(val3)) == 4 and re.search("[0-9][0-9].",val3) != None:
        
        val3 = str ( round(val*12*1.1,2) )+"0"    
        
    return '${} each, or a crazy, crazy ${} per dozen!'.format(str(val2),str(val3))
