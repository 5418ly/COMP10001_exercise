var=int(input("How many days have you lived? "))
print("You are {} years young!".format(str(var//365)))
print("You have {} days until you next get to boogie down.".format(str(365-var%365)))
     