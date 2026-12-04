import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
game_images =[rock, paper, scissors]
persons_answer=int(input("Rock, Paper, or Scissors 0,1,2: "))
if persons_answer <=2 and persons_answer >= 0:
    print("Person choice:")
    print(game_images[persons_answer])
computers_choice = random.randint(0,2)
print("Computer choice:")
print(game_images[computers_choice])

if persons_answer == computers_choice:
    print("Try Again!")
elif persons_answer > computers_choice:
    if persons_answer == 2 and computers_choice ==0:
        print("You lose!")
    elif persons_answer == 0 and computers_choice == 2:
        print("You win!")
    else:
        print("You win!")
else:
    print("You lose!")



