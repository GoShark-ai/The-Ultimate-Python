# Create tables using the for loop

tableof = str(input("Genrate my table for : ")).strip()

if (
    tableof.isdigit() and len(tableof) >= 1
):
    pass # pass is used when we don't want to perform any action.

else:
    print("Please Enter the digit !")

print("="*35,f"Table Of {tableof}","="*35)
for number in range(1,10+1):
    answer = int(tableof) * number
    print(f"{int(tableof)} X {number} = {answer}")
print("="*70)