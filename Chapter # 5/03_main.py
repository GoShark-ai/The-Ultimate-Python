# Here We using the dictionary method's

# How to get's a keys of an dictionary

data={
    "Company":"OpenAI"
    ,"Co-Founder":"Sam-Altman"
    ,"Salary":85000
    ,"role":"backend developer"
    ,"Job-founds":True
}

keys_data = list(data.keys())

print(f"\n{keys_data}")

# if you don't need this [] in your output
# so unpack you list by using '*'.
print(*keys_data)

# how to get values of dictionary

values_data = list(data.values())

# for /n adding next line it is called escape sequence of character 
print(f"\n{values_data}")

# if need to unpack the list used again '*' :
print(*values_data)