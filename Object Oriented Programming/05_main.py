class show:
    # Which methods require the self parameter, and which do not?
    
    @staticmethod 
    def hello(): 
        print("Hello World ! The First Line of Every Programming Language")

    """
    - Cannot directly access instance variables using self.
    - Cannot directly access class variables using cls.
    """
machine = show()
machine.hello()