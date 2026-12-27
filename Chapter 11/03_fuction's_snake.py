find = (2,4,6,1,3,7,8,9,10,11)

# filter(function, iterable)

# Check the Whether value is even
find_even = lambda val : (val % 2 == 0)

# Filter even values from 'find' which is tupple
get_even = tuple(filter(find_even,find))

# return the tupple of even integar's
print(f"even{get_even}")

# Check the Whether value is odd
find_odd = lambda val : (val % 2 != 0)

# Filter odd values from 'find' which is tupple
get_odd = tuple(filter(find_odd,find))

# return the tupple of odd integar's
print(f"Odd{get_odd}")