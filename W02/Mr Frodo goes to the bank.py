import math
str1="How much money would you like to invest, Mr Frodo? "
str2="How many days would you like to invest this for? " 
print( "After that time you will have: ${}".format( float(input(str1))*  (1+ 4.5/100/12)**(math.floor(int(input(str2))/31) )))