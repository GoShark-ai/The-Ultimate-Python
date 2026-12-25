name = ["Umar","Ali","Bilal","Asif"]

give_name = str(input("Enter the name : ")).capitalize()

for index,item in enumerate(name,start=1):
    if item == give_name:
        print(f"{give_name} Found at {index} ✅")
        break

else:
    print(f"{give_name} Not Found ❌")