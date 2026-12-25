data = {
    "Company": "OpenAI",
    "Salary": 85000, # Removed
    "role": "backend developer", # .popitem remove the last item of the dict.
    "Country": "Pakistan" # Removed
}

"""challenge"""
# 1. Remove Country using pop()
data.pop("Country")
# 2. Store removed Salary in a variable
salary_value = data.pop("Salary")
# 3. Print the removed Salary
print(f"Delete Key(salary) , value :{salary_value}")
# 4. Remove last inserted item using popitem()
ff = data.popitem() # it returns a tuple -> ('role', 'backend developer')

print(ff)

# Output
print(data)

