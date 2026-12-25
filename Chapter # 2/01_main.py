# Basic Typecasting

# if you can change the type of the 'data' it can give an error,because it is the string & string are immuteable
data = "Yellow"

integar = str(12)

print(integar) # you will see never change exactly like you can print comman integar

# how to check the type of the variable

print(type(integar)) # type() tell's the datatype of the variable

float_type = float(integar) + 4.4 # 12 + 4.4 = 16.4

print(float_type)

"""
• String (str): Only an empty string "" gives False. Even a single space " " gives True.
• Integer (int): Only 0 gives False. Negative numbers like -5 still give True.
• Float (float): Only 0.0 gives False.
• NoneType: None always gives False.
• Empty Lists or Groups: Empty collections like [], (), {}, or set() give False.
"""

value = "" # bool gives false
zero = 0 # bool gives false
emprty = None # bool gives false
floatzero = 0.0 # bool gives false
negval = -144 # bool gives false

print(bool(value))
print(bool(zero))
print(bool(emprty))
print(bool(floatzero))
print(bool(negval))