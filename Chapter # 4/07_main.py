# Tupple Method's 

mytupple = (1,2,3)
previoustupple = (4,5,6)

concatenate = mytupple + previoustupple
print(concatenate)

# checking Repeation of the value in the tupple

check_repeatval = (1,2,2,44,44,5,6,7)
tellme_repeated = check_repeatval.count(44)
print(tellme_repeated)

# How to check the which value on which index ?

# .index(44) only returns the index of the FIRST 44 it finds (index 3) 
# if index == 3 : it break quickly that reason it giveing us index : '3'
tellme_index = check_repeatval.index(44)
print(tellme_index)

# easy way :

print(44 in check_repeatval) # return booleans sames like .index
