# Here We using the dictionary method's

data={
    "Company":"OpenAI"
    ,"Co-Founder":"Sam-Altman"
    ,"Salary":85000
    ,"role":"backend developer"
    ,"Job-founds":True
}

# pass key to get value

get_company = data.get("Company")
job_availability = data.get("Job-founds")
print(" Company-name :" ,get_company ,"\n","Job Available :", job_availability)

# How to update the value of an dictionary
role = "frontend"
data.update({"role":f"{role}"})
print(" Role :" , data["role"])

data.update( { "Salary": list(data.items())[2][1] - 10000 } )
print(" Salary :" , data["Salary"])

data.update( { "Job-founds": data["Job-founds"]==False } )
print(" Job_intention :" , data["Job-founds"])

# How to delete the value in the dictionary and used in more area's 

del data["Co-Founder"]
data["Co-Founder"] = "Linus Torvalds"

print(data)

"""
Method	Purpose
pop("Salary")	        Removes key and returns its value
del data["Salary"]	    Removes key-value pair
popitem()	            Removes last inserted pair
clear()	                Removes all dictionary items
"""