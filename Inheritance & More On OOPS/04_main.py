# Multilevel Inheritance with use of .super

# parent -> child -> child -> .....
class parent:
    def __init__(self):
        print("constructor of A")

    a = 24    
        

class child1(parent):
    def __init__(self):
        super().__init__() # call parent __init__ constructor <- (parent);
        print("constructor of B")

    b = 12    
        
class child2(child1):
    def __init__(self):
        super().__init__() # call parent __init__ constructor <- (child1);
        print("constructor of C")
        
    c = 36

o = child2()  # having all of values classes (a,b,c)
print(o.a,o.b,o.c)