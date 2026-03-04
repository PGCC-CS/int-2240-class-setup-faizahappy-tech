# Lab 5

# Store the random numbers to list
# Dice rolling simulator - Uses loop to generate and store 5 dice values

import random
#store the random numbers in list
RoleDice = []
#While Loop the user wants to roll the dice
RollAgain = "yes"
while RollAgain == "yes":
    print("Roll Again")


    #Display a 3 random number in the range of 1 through 6
    Dice1 = random.randint(1, 6)
    print(Dice1)
    Dice2 = random.randint(1, 6)
    print(Dice2)
    Dice3 = random.randint(1, 6)
    print(Dice3)
    RoleDice.append(Dice1)
    RoleDice.append(Dice2)
    RoleDice.append(Dice3)
    print("Their values are:")
    print(Dice1)
    print(Dice2)
    print(Dice3)
    again = input("Roll Again? (y/n):")
    print (RoleDice)
#Ask the user if he or she wants to roll the dice again

