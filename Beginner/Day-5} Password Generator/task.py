import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

password =""
for char in range(1, nr_letters + 1):
    random_char = random.choice(letters)
    password += random_char
for char in range(1, nr_symbols + 1):
    random_char = random.choice(symbols)
    password += random_char
for char in range(1, nr_numbers + 1):
    random_char = random.choice(numbers)
    password += random_char
print(password)

#shuffle
password_list=[]
for char in password:
    password_list.append(char)
print(password_list)

new_password = ""
for i in range(0, len(password)):
    new_password+=random.choice(password_list)
print(new_password)

password_3 =""
for char in   range(1, 5) :
    password_3 += random.choice(letters)
for char in range(1, 5):
    password_3 += random.choice(symbols)
for char in range(1, 5):
    password_3 += random.choice(numbers)
print(password_3)

print(random.randint(0, 4))