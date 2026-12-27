# How to read the first line of the file

# using the .readline() fuction
with open("File's\\python.txt",'r') as f:
    content = f.readline()
    print(content)

# Create a new file using 'x' mode

# with open("File's\\xpython.txt",'x') as f: # In x mode, if the file already exists, Python raises FileExistsError.
#     f.write("Programmer Can thick not build after break")

# print("File Sucessfully Created or Wroted")

# Using readlines() – Read all lines as a list
with open("File's\\kernel.txt",'r') as f: # return a list which have \nlines in your file
    c = f.readlines()

    print(c)