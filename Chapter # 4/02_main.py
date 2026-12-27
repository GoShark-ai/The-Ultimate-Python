# indexing in list

data = ["Samsung","Iphone",True,3.14,False]

# indexing start with zero from left to right
# indexing start with -1 from right to left

first_element = data[0]

print(data)
print(first_element , type(first_element))

print("="*40)
# how to sum of two values and multiply ?
values = [2,3,3,4]

print(f"Sum {values[0] + values[-1]}") # 2 + 4 = 6

print(f"Product {values[1] * values[2]}") # 3 + 3 = 6
print("="*40)

# How to update the particular value 

data[1] = "Redmagic"
data[3] = 3.1444
print(data)
