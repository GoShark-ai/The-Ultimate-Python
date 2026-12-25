# Calculator Arithmetic Operation between two number's

first_integar = int(input("Enter the First Number : "))
second_integar = int(input("Enter the Second Number : "))
operator = str(input("Operation (+,-,/,*) : "))

if operator == "+":
    result = first_integar + second_integar
    print(result)
elif operator == "-":
    result = first_integar - second_integar
    print(result)
elif operator == "*":
    result = first_integar * second_integar
    print(result)
elif operator == "/":
    result = first_integar / second_integar
    print(result)
elif first_integar < 0 or second_integar <0:
    print("Please Enter the Positive Values ")

else:
    print("Please Enter the vaild values ❌")