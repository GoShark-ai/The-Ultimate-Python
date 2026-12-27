# String method's

string = str(input("Enter the string : ")).lower()

# we learn using the condition

if string.startswith("h") and string.endswith("rry"):
    print("You Are Harry ?")

elif len(string) == 4:
    print("Are you Umar ?")

else:
    print("Anybody us ?")

stt = 'kermonel'

# give the index of the character 
give_index = stt.count("r")
print(give_index)

# give uppercase the first character
string_capitalize = stt.capitalize()
print(string_capitalize)

