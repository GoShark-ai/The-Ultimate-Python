# Introduction to Error Handling:
# try , except , finally , else 


try:
    number = int(input("Enter the number : "))
    print(number)

except ValueError: 
    print("value error alert !")

else: # the block run when try execute sucessfully !
    print("Hello World !") 