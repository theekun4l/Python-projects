# Password Attempt Limiter
# This program checks a user-entered password and limits the number of attempts.

correct_password = 'Python'  # storing the correct password
starting_try = 0             # counter to track number of attempts made
maximum_tries = 5            # maximum allowed attempts

while True:  # infinite loop to keep asking for password
    Password = input("Enter your password: ")  # taking password input from user

    if correct_password == Password:  # checking if password is correct
        print("Access granted. Password is correct.")
        break
    elif starting_try == maximum_tries:  # checking if maximum attempts are reached
        print("Maximum attempts exceeded. Account has been locked.")
        break
    else:
        print("Incorrect password. Please try again.")
        starting_try += 1  # increasing attempt count after wrong password