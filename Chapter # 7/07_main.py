# enumerate in loops

# we iterate on list tupple or dicts

marks = (12,45,34,89,76)
name = ["ali","asif","salman","bilal","Umar"]

student_data = {
    "name":"harry",
    "role":"AI Engginer",
    "language":"python"
}

"""
We use enumerate() to get two things together:
1. Index = Item number (position).
2. Value = Actual item.
"""
print('='*45)

# Apply on list
for location,item in enumerate(name,start=1):
    print(location,item)

print('='*45)

# Apply on tupple
for index , value in enumerate(marks,start=1):
    print(index,"",value)

print('='*45)

# apply on dictionary
for index , (key,val) in enumerate(student_data.items(),start=1):
    print(index, key ,val)

print('='*45)

# apply on set

myset = {"Book","Pen","Pencil","class"}

for index,itemof in enumerate(myset,start=1):
    print(index,itemof)