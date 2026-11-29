"""
For CS 161P Final Project

Game: OPERATION: CRACK THE VAULT
Description: Player guesses the number and gets clues until correct guess or 20 attempts
Author: Jesse
Date: 11/27/26
"""

import random

game_intro = """NICHOLAS SAGE WELCOMES YOU TO
 OPERATION: CRACK THE VAULT
  A Number Guessing Game!

AGENT SHADOW,

Your covert mission is to crack the code on the Vault of Secrets!
* Three-digit number
* Between 1000 and 9999

You will be given clues along the way!
* EXACT MATCH    - Correct digit and position
* WRONG POSITION - Correct digit but wrong position
* MISS           - Digit is nowhere in the code

Reward:
* Earn up to 500 gold coins!
* Each wrong guess deducts 25 coins.

The mission starts now, Agent!
"""

# Welcome the player and explain the rules
print(game_intro)

# Generate the random number
vault_code = str(random.randint(1000, 9999))

# Counter for number of guesses
attempts = 0

# Counter for number of available coins
coins = 500

game_over = False

while not game_over:
    
    # Ask player for a guess (remove accidental spaces)
    guess = input("Enter your guess! ").strip()

    # Check if guess is not 4 characters or not digits
    if len(guess) != 4 or not guess.isdigit():
        print("Agent, you must enter exactly 4 digits!")
        print("")

    # Check if guess is not between 1000 and 9999
    elif int(guess) < 1000:
        print("Agent, the number must be between 1000 and 9999!")
        print("")

    else:
        # add 1 to count of guesses
        attempts += 1

        # check if guess is correct
        if guess == vault_code:

            # Messages shown when player cracks the code
            win_message = """
* . * . * . * . * . * . * . * . *
         ACCESS GRANTED
  YOU CRACKED THE CODE, AGENT!
* . * . * . * . * . * . * . * . *
"""
            print(win_message)
            print("The secret code was " + str(vault_code) + "!")
            print("Opening the Vault of Secrets took you " + str(attempts) + " attempts.")
            print("Your reward: " + str(coins) + " gold coins!")
            print()
            print("MISSION SUCCESSFUL")

            game_over = True

        else:

            # Deduct coins after incorrect guess
            coins = coins - 25

            # Show clues for each digit / digit position
            print()
            print("CLUES:")

            for index in range(4):

                if guess[index] == vault_code[index]:
                    print(guess[index] + ": Exact Match!")

                elif guess[index] in vault_code:
                    print(guess[index] + ": Wrong Position")

                else:
                    print(guess[index] + ": Miss")

            # Show number of attempts & coins
            print()
            print()
            print("Codes tried: " + str(attempts) + "  Coins available: " + str(coins))

            # Check if player's run out of available coins
            if coins == 0:

                # Lose message (no more coins / 20 inccorect guesses)
                print()
                print("The secret code was " + str(vault_code))
                print()
                print("NO MORE COINS AVAILABLE")
                print("THE VAULT REMAINS LOCKED")
                print("")
                print("This concludes your mission.")

                game_over = True

# Closing message
print("Until next time, Agent Shadow!")
