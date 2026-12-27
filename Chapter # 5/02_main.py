# Here We using the dictionary method's

data={
    "Company":"OpenAI"
    ,"Co-Founder":"Sam-Altman"
    ,"Salary":85000
    ,"role":"backend developer"
    ,"Job-founds":True
}

print(data.values())

# dict_items([('Company', 'OpenAI'), ('Co-Founder', 'Sam-Altman'), ('Salary', 85000), 
# ('role', 'backend developer'), ('Job-founds', True)])

# How to get the second items of (key,value) in dict but you notice the .items giving a list of tupple
# means first you can typecast dict to list and index to get values/.

first_item = list(data.items())[0]

print(f"Company : {first_item[1]}")

second_item = list(data.items())[2][1] - 5000 # Salary - 5000 = 80000

print(f"Pakage : {second_item}")