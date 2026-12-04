import random

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]


def calculate_total(hand):
    total = sum(hand)
    aces = hand.count(11)


    while total > 21 and aces > 0:
        total -= 10
        aces -= 1

    return total


def ask_yes_no(prompt):
    answer = input(prompt).strip().lower()
    while answer not in ("y", "n"):
        answer = input("Please enter y or n: ").strip().lower()
    return answer


game_over = False

while not game_over:
    computers_first_2 = random.choices(cards, k=2)
    persons_firsts_2 = random.choices(cards, k=2)

    computers_cards = computers_first_2.copy()
    persons_cards = persons_firsts_2.copy()

    computers_total = calculate_total(computers_cards)
    persons_total = calculate_total(persons_cards)

    computer_check = computers_total == 21
    persons_check = persons_total == 21

    print(f"\nYour cards: {persons_cards}, total: {persons_total}")
    print(f"Dealer's first card: {computers_cards[0]}")

    if not computer_check and not persons_check:
        while persons_total < 21:
            answer = ask_yes_no("Would you like another card? (y/n): ")
            if answer == "n":
                break

            person_choice = random.choice(cards)
            persons_cards.append(person_choice)
            persons_total = calculate_total(persons_cards)
            print(f"Your cards: {persons_cards}, total: {persons_total}")

        if persons_total <= 21:
            while computers_total < 17:
                computer_choice = random.choice(cards)
                computers_cards.append(computer_choice)
                computers_total = calculate_total(computers_cards)

    print(f"\nYour final hand: {persons_cards}, total: {persons_total}")
    print(f"Dealer's final hand: {computers_cards}, total: {computers_total}")

    if computer_check and persons_check:
        print("Both have blackjack. It's a tie!")
    elif computer_check:
        print("Dealer has blackjack. You lose!")
    elif persons_check:
        print("Blackjack! You win!")
    elif persons_total > 21:
        print("You went over 21. You lose!")
    elif computers_total > 21:
        print("Dealer went over 21. You win!")
    elif persons_total == computers_total:
        print("It's a tie!")
    elif persons_total > computers_total:
        print("You win!")
    else:
        print("Dealer wins!")

    answer = ask_yes_no("\nWould you like to play again? (y/n): ")
    game_over = answer == "n"