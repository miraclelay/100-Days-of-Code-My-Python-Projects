print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))
percentage = tip/100
final_amount=(bill + bill*percentage )/people
amount_per_person =round(final_amount)
print(f"Each person should pay: ${amount_per_person}")

