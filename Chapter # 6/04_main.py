# set method
create_emprty = set() # Emprty set create like this

print(create_emprty) 
# adding mulitples items in sets

myset = {"hello",True,603.4}

myset.update([2,4,3,"Microsoft"])
print(myset)

myset.discard("hello") #it can remove like pop without any error
print(myset)

# you can made the copy of set like dict or list 
copy_set = myset.copy()

# Emprty the set
myset.clear()

print(f"org_set = {myset}")
print(f"copy = {copy_set}")