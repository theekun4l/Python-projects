# Dice Rolling Game
# This program simulates rolling a dice until the user chooses to quit.

import random  # importing random module to generate random numbers

while True:  # infinite loop to keep the game running
    choice = input("Press enter to play game or enter 'q' to quit: ")
    choice = choice.strip()  # removing extra spaces from user input

    if choice == 'q':  # condition to quit the game
        print("Quitting game!!!")
        break
    elif choice == '':  # pressing Enter rolls the dice
        print("Your number is:", random.randint(1,6))  # generating a random number between 1 and 6
        continue
    else:  # handling invalid input
        print("invalid input!!!")
        continue