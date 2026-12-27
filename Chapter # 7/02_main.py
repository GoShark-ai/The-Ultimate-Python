# A for loop is used when we know how many times to repeat code or 
# when we want to access items in a sequence.

# range() generates a sequence of numbers.
# Syntax: range(start, stop, step)
n = 100

# for i in range(1,n+1):  
#     print(i)

# printing even number between 1 - 100
# print("\n","="*30,"Even Number","="*30)
# for i in range(2,n+1,2):
#     print(i)

# # printing odd number between 1 - 100    
# print("\n","="*30,"Odd Number","="*30)
# for i in range(1,n+1,2):
#     print(i)


# # printing even number between 1 - 100 using (reverse method)
print("\n","="*30,"Reverse Even Number","="*30)

x = 100
for reverse_order in range(x , 0 , -2):
    print(reverse_order)

# # printing odd number between 1 - 100 using (reverse method)
print("\n","="*30,"Reverse Odd Number","="*30)

x = 99
for reverse_order in range(x , 0 , -2):
    print(reverse_order)