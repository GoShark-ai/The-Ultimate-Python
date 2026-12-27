integars = [10,2,5,4]

# map(function, iterable)

product = lambda value: value * value # [100,4,25,16]

# map is used to iterate fuction particular thing's
iterate_map = list(map(product,integars))

print(iterate_map)

"""
# map() applies a particular function or lambda to every element 
# of an iterable.
Basically Applies on :
- List
- Tuple
- Set
- String
- Dictionary
- range()
"""