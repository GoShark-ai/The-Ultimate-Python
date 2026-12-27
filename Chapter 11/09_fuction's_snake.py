"""
Complex way to create square number using loop !
numbers = [1, 2, 3, 4, 5]

squares = []

for num in numbers:
    squares.append(num * num)

print(squares)
"""

"""EASY WAY USING : List Comprehensions"""

values = [1,2,3,4,5,6]

sqlist = [num*num for num in values]

print(sqlist)
