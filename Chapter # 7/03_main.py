# even/odd number finding using the easy method
choice = str(input(">> Print odd or even : ")).lower()
index_choices = ["even","odd"]
x = int(input(">> Enter the end point : "))

if choice == index_choices[0]:
    for number in range(1,x+1):
        if number % 2 == 0:
            print(number)

elif choice == index_choices[1]:
    for number in range(1,x+1):
        if number % 2 == 0:
            continue #continue statement skips the current iteration
        print(number)

elif not choice in index_choices:
    print("Please Enter Choice in [even,odd] only ⚠️")

else:
    print("Try Another 🙋‍♂️")