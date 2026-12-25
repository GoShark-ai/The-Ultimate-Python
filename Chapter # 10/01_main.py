# Introduction to Error Handling:
# try , except , finally , else 

# val = int(input("Enter a number: "))
# Typing text instead of a whole number causes a ValueError, 
# which crashes the program before the next lines can run.

try:
    number = int(input("Enter the Number : "))

except ValueError:
    print("Please Enter the Integar not string ❌")

print("hello!") # and it can executed and error can stop it to execute !