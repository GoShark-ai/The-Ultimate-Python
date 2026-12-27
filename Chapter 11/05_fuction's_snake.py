from functools import reduce

# Find Maximum value using the reduce

values = [0,90,180,270,360]

find_max = lambda a , b : a if a > b else b
get_max = reduce(find_max,values)

print(get_max)

# Combine Strings using the 'reduce' fuction

string = ["Hello" , "Python" , "World"]

combine_str = reduce(lambda a , b : a+" "+b , string)

print(combine_str)