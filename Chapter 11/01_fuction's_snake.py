
# Return to a to the power of the b
def main(a,b):
    return a ** b 

power = main(2,2)
print(power)

# The Easy method :
# lambda parameter : expression // Perform Operation on parameter 
power2 = lambda a,b : a**b

print(power2(2,2))

# You will see same result 