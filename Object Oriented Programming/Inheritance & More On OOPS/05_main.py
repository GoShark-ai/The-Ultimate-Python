# A class method is a method which is bound to the class and not the object of the class.
# @classmethod decorator is used to create a class method.

# Using self, we can create and modify instance attributes.
# class Microsoft:
#     CEO = "Satya Nadella"
#     OS = "Windows"

#     def about(self):
#         print(f"The Microsoft CEO Name is {self.CEO}")

# run = Microsoft()

# run.CEO = "Bill Gates"
# run.about()

# Using cls, we can access and modify class attributes.

class Microsoft:
    CEO = "Satya Nadella"
    OS = "Windows"

    @classmethod
    def custom_ceo(cls,name):
        cls.CEO = name

    @classmethod
    def about(cls):
        print(f"The Microsoft CEO Name is {cls.CEO}")

run = Microsoft()

run.custom_ceo("Elon Musk")

run.CEO = "Harry"  # Creates an instance attribute without changing the original class attribute.

run.about()