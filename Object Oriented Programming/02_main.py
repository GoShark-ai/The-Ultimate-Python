# Instance attributes take preference over class attributes 

class Company:
    name = "Google" # class attribute
    Salary = "12LPA" # class attribute
    is_present = True # class attribute

Job_specs = Company()

Job_specs.name = "Microsoft" # Instance Attribute change the class attribute.
Job_specs.is_present = False # Instance Attribute change the class attribute.
print(f"Job Present = {Job_specs.is_present}",f", Company = {Job_specs.name}")