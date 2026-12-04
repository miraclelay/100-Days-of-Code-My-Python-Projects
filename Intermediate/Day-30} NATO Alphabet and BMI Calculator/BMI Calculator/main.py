#FileNotFound
# if the file doesn't exist, it creates after except
# try:
#     file = open("a_file.txt")
#     a_dictionary = {"key":"value"}
#     print(a_dictionary["sdfs"])
# except FileNotFoundError:
#     file = open("a_file.txt", "w")
#     file.write("Something")
# except KeyError:
#     print("That key does not exist")
# else:
#     content = file.read()
#     print(content)
# finally:
#     raise TypeError("This is an error I made up")

weight = float(input("Weight (kg): "))
height = float(input("Height (cm): "))

if height > 300:
    raise ValueError("Height should not be greater than 3")

bmi = weight / (height ** 2)
print(bmi)