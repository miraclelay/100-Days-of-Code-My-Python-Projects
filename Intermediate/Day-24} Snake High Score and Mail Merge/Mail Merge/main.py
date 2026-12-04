#TODO: Create a letter using starting_letter.txt

list=[]

with open("./Input/Names/invited_names.txt","r") as file:
    for name in file:
        list.append(name)
print(list)
with open("./Input/Letters/starting_letter.txt","r") as file:
    content = file.read()

for name in list:
    name = name.strip()
    x = content.replace("[name]",name)
    print(x)
    file_2 = open(f"./Output/ReadyToSend/{name}.txt","w")
    file_2.write(x)





#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: This method will help you: https://www.w3schools.com/python/ref_string_strip.asp