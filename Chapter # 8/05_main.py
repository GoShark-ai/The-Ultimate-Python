def power(x,y):
    value = x
    onpower = y
    result = value ** onpower
    
    return value , onpower , result

value, onpower, constpower = power(4, 2)

print(f"{value} ^ {onpower} = {constpower}")

def persentage(a,b):
    numerator = a
    denominator = b 

    if (numerator <= denominator):
        formula = (numerator / denominator) * 100
        return numerator,denominator,formula

    else:
        print("Invalid Input! Denominator cannot be zero.")

numerator,denominator,formula = persentage(20,100)

print(f"({numerator} / {denominator}) × 100 = {formula}%")

def square_root(const):
    value = const
    sqrt = value ** 0.5

    return value , sqrt

value , sqroot = square_root(25)

print(f"√{value} = {round(sqroot)}")

# Dry Run
"""
idx	result = result × i
1	1
2	2
3	6
4	24
5	120
"""

constants = []

def factorial(n):
    letval = 1

    for i in range(1,n+1):
        constants.append(i)
        letval *= i

    return letval

constfact = factorial(10)

if constfact is None:
    exit()

print(*constants, sep=' × ', end=f" = {constfact}\n")