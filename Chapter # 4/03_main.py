import math

# steping in list

split_text = [2,4,6,8,10]

# Use ':' 
# Use []
# Use [Start:End:step]
# Use one extra step
print(split_text[0:2])

sum_list = sum(split_text[0:2])
print(f"Sum of list = {sum_list}")

all_list = split_text[0:] # Print all Element
print(all_list)

# For Multiplication of set,list,tupple used -> math.prod()
product_list = math.prod(split_text[0::4])
print(f"Product of list = {product_list}")

# but indexing is used to acess the value or performing CRUD operation not applying operation