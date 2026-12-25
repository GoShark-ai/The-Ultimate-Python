class journey:
    # Whose fuction & method's that startwiths underscore and endwiths underscore 
    # is called dunder method.

    def __init__(self): # Automatically executed !
        self.name = "Michael"
        self.role = "Software Engginer"
        self.salary = 12000000
        self.company = "Microsoft"
        self.is_working = True

        if self.is_working is False:
            self.is_working = "Can't"
        else: 
            self.is_working = "consistently"

    def show_data(self):
        print(f"Hello ! my name is {self.name} and become {self.role} and currently working in {self.company} , and i earn {self.salary} per month & currently i'm {self.is_working} working.")

tour = journey()

tour.show_data()