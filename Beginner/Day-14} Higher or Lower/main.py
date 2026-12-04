import random
import art
from game_data import data
def higher_or_lower():
    # create a dictionary name with his/her followers count
    print(art.logo)

    game_over = False
    score = 0
    while game_over == False:

        #chose two random name
        random_pairs =random.sample(data,2)
        print(random_pairs)
        """
        {
        'name': 'Cristiano Ronaldo',
        'follower_count': 215,
        'description': 'Footballer',
        'country': 'Portugal'
        }
        """


        #show choices

        print("Compare A: " + random_pairs[0]["name"])
        print(art.vs)
        print("Compare B: " + random_pairs[1]["name"])

        # compare these two celebrity and find who has more follower
        if int(random_pairs[0]['follower_count']) > int(random_pairs[1]['follower_count']):
            answer_com = "a"
        elif int(random_pairs[0]['follower_count']) < int(random_pairs[1]['follower_count']):
            answer_com = "b"
        # ask user who has more followers
        answer_per = input("Which one has more followers? (Answer a/b) ")

        # compare the celebrity on input and response with correct or wrong
        if answer_com == answer_per:
            score += 1
            print(f"Correct. The next :) Your score:  {score}")

        else:
            print(f"Sorry. That's wrong. Final score: {score}")
            game_over = True

higher_or_lower()