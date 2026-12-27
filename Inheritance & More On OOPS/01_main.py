# Inheritance
# Inheritance is a way of creating a new class from an existing class.
# Inherit means to receive something from a parent. 


class Employee: # Parent Class (base)
    def Myintro(self):
        self.name = str(input("Enter the name : "))
        self.lang = str(input("Enter the Language whose you are used : "))
        self.role = str(input("Enter the role : "))

   

# Inherit Employee Class to worker class

class worker(Employee): # Inherit class (Derived)
     def show_mydata(self):
        print(f"Hello ! My name is {self.name} and I become a {self.role} & Using the {self.lang}programming Language")



secondobj = worker()

secondobj.Myintro()
secondobj.show_mydata()