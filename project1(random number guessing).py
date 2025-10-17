#number guessing game

import random
print("Welcome to the number guessing game!")

secret_no=random.randint(1,50)


while True:
    guess=int(input("Enter a number(1-50) :"))
    if secret_no == guess:
        print("Hurrayyy🥳! You're guess is right")
        break

    elif secret_no > guess:
        print("Too low🔽")

    elif secret_no < guess:
        print("Too high🔼")

    else:
        print("Please enter a valid number")