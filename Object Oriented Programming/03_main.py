# - `return` → Sends a value out of the function.
# - `self` → Receives the object inside the method.

class Computer:

    Company = "HP" # Global Variable
    #Without `self`, we cannot access local variables from another method, 
    # but we can access global variables.
    def show_information(self):
        # Local Variables
        self.Type = "sff"
        self.genration = 6
        print(f"You have {self.Company} Desktop this is {self.Type} and Genration is {self.genration}")


Process_computer = Computer()
# print(Process_computer.Type) # AttributeError 
# if can't add the self parameter because without self it   
# # can acess the local variables / class attributes

Process_computer.show_information()