A = {"python","C++","Flask","CSS"}
B = {"HTML","CSS","python","JS"}

print('='*40)
print(f"A = {A}")
print(f"B = {B}")
print('='*40)


print(f"union = {A.union(B)}") # Combine A and B set with repeating the value
print(f"intersection = {A.intersection(B)}") # Comman items
print(f"Difference = {A.difference(B)}") # Find items in first Set but not in second set
print(f"symmetric_difference = {A.symmetric_difference(B)}") # ignore same ; and print remain items