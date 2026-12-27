# Need Revision
class age:
    def __init__(self):
        self.number = 0
    @property
    def value(self):
        return self.number

    @value.setter
    def value(self, value):
        if value >= 18:
            self.number = value
        else:
            print("Only Adults Can Access")

o = age()


o.value = 100

print(o.value)