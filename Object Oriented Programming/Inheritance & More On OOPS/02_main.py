# Multiple Inheritance 

# This is for your instance
# parent1(property) + parent2(property) = child

# parent1
class Employee:
    Employee_name = "Robert Thomas"
    Company = "Microsoft"

    def intro_employee(self):
        print(f"My Name is {self.Employee_name} & I Working at {self.Company}")

# parent2
class Developer:
    language = "Python"

    def developer_language(self):
        print(f"In Microsoft we need only : {self.language}")

# child inherit by Employee and Developer
class coder(Employee,Developer):
    def result(self):
        print(f"Welcome to {self.Company} ! Here Employee Name is {self.Employee_name} and this company strickly focuses on {self.language} programming language for making windows better and enroll AI in especially Copilot.")

Inherit_child  = coder()
Inherit_child.result()