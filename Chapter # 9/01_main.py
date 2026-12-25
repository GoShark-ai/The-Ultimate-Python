# Introduction to file I/O

# File I/O means File Input / Output.

# how to read the file and get the data of the file ?

# if you can you only slash it can given an error becuase escape character startwith single slash.
# there is a reason to use double slash \\

with open("File's\\hello.txt" ,'r') as file:
    data = file.read()
    print(data)

# How to write data in a file using "w" mode
# It removes all previous text and writes new content.

with open("File's\\hello.txt", "w") as file:
    file.write("Text Added !")


# How to append data in a file using "a" mode
# It adds new text at the end of an existing file
# without deleting its previous content.

with open("File's\\hello.txt", "a") as file:
    file.write("\nBug Detected !")  # \n moves text to the next line

with open("File's\\ew.txt", "r") as file:
    content = file.read(5)  # Read only the first 5 characters
    print(file.tell())     # Show the current file pointer position (5)
    print(content)         # Print the 5 characters read

# remember python pointer position start with 0
with open("File's\\ew.txt", "r") as file:
    file.seek(2)       # Move the file pointer to position 2
    c = file.read()    # Read all content from position 2 to the end
    print(c)           # Print the remaining content