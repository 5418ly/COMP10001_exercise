suspects = [("Max Zorin", "Kills with guns", "Chip Tycoon"), ("Hugo Drax",), ("Jaws", "Bites people", "Mutant"), ("Nick Nack", "Really short"), ("Le Chiffre", "Good at poker", "Really evil"), ("Francisco Scaramanga", "Has a Golden Gun", "Probably will melt"), ("Mr Big", "Also the name of a rock band", "Dictator of San Monique")]

# write your program here
var = input("WHO DID IT HUGO!? ")
var=int(var)%7
str1=suspects[var][0]
print("It was {}".format(str1))
print("Data: "+str(suspects[var][1:]))