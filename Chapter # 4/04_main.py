# List Method's

Characters = ["batman","superman","price","ghost"]

# 'Soap' can Add in the end of the list
Characters.append("soap")
print(Characters)

# This method can reverse the string like [1,2,3] to [3,2,1]
# Characters.reverse()
# print(Characters)

# it can add on at index[2]["superman"] but 'superman' can't remove to move -> next print to check
Characters.insert(1,"Hello")
print(Characters)

# How to delete the value in list ?
Characters.pop(0) # it can remove the batman completly
print(Characters)

# how to arrange the list in descending order ?
numbers = [194,664,1,884,345,567,666,1]
descending_order = numbers.sort()
print(numbers)

# you just give index for instance the index[2] or index[5] = 13 means '13' repeat in the list two 
# times and the output is 2 this is the fuction the of the .count()

repeatation = numbers.count(1)
print(repeatation)
# how to make the copy of the list

copy_list = numbers.copy()
print(copy_list)

# how to get emprty list
emprty_list = numbers.clear()

print(f"Clear {emprty_list}")

print(numbers)
print(copy_list)
