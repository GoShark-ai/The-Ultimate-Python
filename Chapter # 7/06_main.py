# break , continue , pass -> code example

number = 100

for i in range(1,number+1):

    if i == 34:
        print("34 Found ✅")
        break # Means you exit this iteration

# iterate loop on list

values = [1,33,62,1,34,89,62,99]

for index in values:
    if index == 1 or index == 62:
        continue # it skip the particular iteration
    print(index)
    print(values)

fruits = ["Apple","banana","cherry"]


# "Using else with a loop means that if the for loop finishes "
# "running successfully without being interrupted by a break,
#  the else block will be executed."
for search in fruits:
    if search == "Apple":
        pass
else:
    print("Apple found ✅")

