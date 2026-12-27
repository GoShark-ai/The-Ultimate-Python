# Introduction to Merge Operator (|)
# The | operator combines two dictionaries and returns a new dictionary.

dict1 = {"name":"umar","lang":"python","class":"9th"}
dict2 = {"OS":"ubuntu","IDE":"Cursor","extension":".py"}

merge_dict = dict1 | dict2
print(merge_dict)