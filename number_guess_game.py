# Number Guessing Game
# This program allows the user to guess a secret number within limited attempts.

attempts = 10  # total number of attempts allowed
number = 13    # secret number to be guessed

print("Welcome to the number guessing game. We have a number that needs to be guessed. You have 10 chances")
print("The secret number is between 1 and 50")

while True:  # infinite loop to keep the game running
    if attempts == 0:  # checking if all attempts are used
         print("Your attempts are exceeded.")
         break

    attempts -= 1  # decreasing attempts after each guess
    guess = int(input("Enter your guess:"))  # taking user's guess as input

    if guess > number:  # condition when guess is greater than the secret number
        print("Your guess is wrong! Try lower")
        print(f"You have {attempts} attempts left. ")
        continue
    elif guess < number:  # condition when guess is less than the secret number
        print("Your guess is wrong! Try higher")
        print(f"You have {attempts} attempts left. ")
        continue
    else:  # condition when guess is correct
        print("Congrats your guess is correct!")
        break

print(f"The number was {number}. Game over!!!")  # final message after game ends