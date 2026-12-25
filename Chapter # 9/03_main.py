# Read using the loops

with open("File's\python.txt","r") as f:
    for lines in f:
        print(lines, end='')

# Writing multiple lines using writelines() it works 
first_text = ["Hello","I'm","Harry"]
second_text = ["Hello","I'm","Jerry"]

with open("File's\\re.txt",'a') as f:
    f.writelines(" ".join(first_text) + "\n")  # Use .join() to add spaces between strings
    f.writelines(" ".join(second_text) + "\n") # Write the second list as a separate line