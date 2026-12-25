# Number Sum Calculator

starting_point = int(input("Enter the starting point : "))
end_point = int(input("Enter the ending point : "))

container = []

for i in range(starting_point,end_point+1):
    container.append(i)

print(*container , sep=" + ")

calculate_sum = sum(container)

print(f"Sum = {calculate_sum}")