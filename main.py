#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp

with open("./input/names/invited_names.txt") as file:
    name_list = file.readlines()

for name in name_list:
    name = name.strip()
    with open("./input/letters/starting_letter.txt") as file:
        letter = file.read()
    letter = letter.replace("[name]", name)
    with open(f"./output/ReadyToSend/{name}.txt", "w", encoding="UTF-8") as file:
        file.write(letter)


