import re
var = int(input("Enter the month (1-12): "))

if var in [1,2,12]:
    print("It's summer. Have fun in the sun!")
elif var in [3,4,5]:
    print("It's autumn. Enjoy the beautiful sunsets!")
elif var in [6,7,8]:
    print("It's winter. Go skiing!")
elif var in [9,10,11]:
    print("It's spring. Check out the spring racing carnival!")
else:
    print("Invalid input. Please enter any number between 1 and 12.")