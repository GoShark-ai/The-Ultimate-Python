from functools import reduce

prime_values = [2,3,5,7]

# Multiplication on prime number's
product_fuction = lambda x,y : x * y

# reduce(function, iterable)

# Perform Multiplication using the 'reduce' fuction
perform_product = reduce(product_fuction,prime_values)

print(perform_product)