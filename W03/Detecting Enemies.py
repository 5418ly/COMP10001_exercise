var=input("Enter your name, soldier: ")
if var in ["0","1","2"]:
    str1="HAHA! You may not pass!!"
    print (str1)
elif var != "":
    str2="Welcome to the camp, {}, if that really is your name.".format(var)
    print (str2)
else:
    str3="A luddite! GO AWAY AT ONCE!"
    print(str3)