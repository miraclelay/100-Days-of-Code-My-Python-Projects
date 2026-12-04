import art
print(art.logo)
# Ask the user for input
dictionary = {}
answer="yes"
while answer=="yes":
    name= input("What is your name?")
    bid = int(input("What is your bid price?$"))
    dictionary[name] = bid
    answer = input("Do you want to continue?").lower()
# Save data into dictionary {name: price}

def highest_bidder():
    max_bid = 0
    winner = ""
    for bidder in dictionary:
        if dictionary[bidder] > max_bid:
            max_bid = dictionary[bidder]
            winner = bidder
    print(f"Auction ended. Winner: {winner} and her/ his bid is ${max_bid}")

# Whether if new bids need to be added
# Compare bids in dictionary
if answer == "no":
    print("Auction ended.")

highest_bidder()



