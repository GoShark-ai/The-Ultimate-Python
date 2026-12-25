data = []
give_data = str(input("Enter the data = "))

if give_data.isdigit():
    data.append(int(give_data))
    print(data)
elif give_data.isalpha():
    data.append(str(give_data))
    print(data)
elif give_data == "":
    print("Please Enter the some data to append your list of data !")
    print(data)
else:
    print("Invaild Operation Performed 🚨")