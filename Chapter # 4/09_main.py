# Slicing / Indexing --Examples

mydata = ("Apple","Orange","Cherry","Watermelon","Papaya")

# Acess the first value of the tupple

first_val = mydata[0]
end_val = mydata[-1]
print(f"mydata(Start={first_val};End={end_val})")

# Perform math operation

numbers = (2,4,6)
sum_val = numbers[0] + numbers[2] 
product = numbers[0] * numbers[1]
print(f"2 X 4 = {product} && 2 + 6 = {sum_val}")

# But you can't Update the values of the tupple or CRUD .

# Steping in tupple
val = (2,3,4,5,6,7,8,9,10)

slice_val = val[3:-1] # 5 to 9 ;skips 10;

print(slice_val)

even_val = val[::2] # take step of two 

print(f"even({even_val})")

val2 = (1,2,3,4,5,6,7,8,9,10)

odd_number = val2[::2] # print odd number

print(f"Odd({odd_number})")