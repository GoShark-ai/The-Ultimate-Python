# Here We using the dictionary method's

data={
    "Company":"OpenAI"
    ,"Co-Founder":"Sam-Altman"
    ,"Salary":85000
    ,"role":"backend developer"
    ,"Job-founds":True
}
# First we make the copy of dict and store it in variable :
copy_dict = data.copy()

copy_dict["Company"] = "Google"
copy_dict["Co-Founder"] = " Sundar Pichai"
print(f"Clone the dictionary : {copy_dict}")
# Remove all the items and gets emprty dict :
data.clear()
print(f"Emprty = {data}")