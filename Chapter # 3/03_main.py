# How to check the give string input is digit or not
std = str(input("Enter string input : "))

if std.isdigit():
    print("The Given input is Digit ✅")
if not std.isdigit():
    print("The Given input is Not Digit ❌")

extra_space =  "                 Commando"
print(extra_space)

# if you can apply the .strip() it can remove the extra spaces
print(extra_space.strip())

# how to check the give input is desimal or alphanumeric

give_in = str(input("Enter the data : "))

if give_in.isalpha():
    print("Alphanumeric")

if give_in.isdecimal():
    print("Desimal")