A = {"Math", "Physics", "Computer", "Chemistry", "English"}
B = {100, 98, 99, 77, 65}

print(".remove()")
print("=" * 50)

# Remove specific values
A.remove("Physics")
B.remove(65)

print(A)
print(B)

print("\n.pop()")
print("=" * 50)

# Remove arbitrary values
removed_A = A.pop()
removed_B = B.pop()

print("Removed A:", removed_A)
print("Removed B:", removed_B)

print("Remaining A:", A)
print("Remaining B:", B)