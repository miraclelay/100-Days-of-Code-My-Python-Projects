import random
import art
print(art.logo)
the_number= random.randint(1,100)


def guessing_game():
    counter = 0
    answer = input("Do you want to hard or easy version(h/e)?")
    if answer == "h":
        counter=5
    elif answer == "e":
        counter=10
    game_over = False
    while game_over== False:
        number= int(input("Guess the number between 1-100"))
        if number < the_number:
            print("Too low")
            counter-=1
            print(f"You have {counter} attempts remaining to guess the number.")
        elif number > the_number:
            print("Too high")
            counter -= 1
            print(f"You have {counter} attempts remaining to guess the number.")
        elif number == the_number:
            print("Correct")
            break

        if counter == 0:
            game_over=True
            print("You don't have a guessing right. You lose")

guessing_game()

