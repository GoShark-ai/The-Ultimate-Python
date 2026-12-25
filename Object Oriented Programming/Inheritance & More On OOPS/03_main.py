# Multilevel Inheritance 

# parent -> child -> child -> .....
class parent:
    a = 10
    def value_a(self):
        print(f"The value of a is : {self.a}")

class child1(parent):
    b = 20
    def value_b(self):
        print(f"The value of b is : {self.b}")

class child2(child1):
    c = 30
    def value_c(self):
        print(f"The value of c is : {self.c}")

print("[Parent]","="*40)
firstobject = parent() # having value a only
firstobject.value_a() # print value of a
print("[Child1]","="*40)
secondobject = child1() # having values a,b only
secondobject.value_a()
secondobject.value_b()
print("[Child2]","="*40)
thirdobject = child2()  # having all of values classes (a,b,c)
thirdobject.value_a()
thirdobject.value_b()
thirdobject.value_c()
print("="*40)