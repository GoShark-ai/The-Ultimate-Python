# Introduction to Condition + Operator

# Simple Grade tracker
# here we use >= <= > < ==
marks = int(input("Enter the total marks in exam : "))
passing_marks = 40

if marks == passing_marks: 
    print("Pass")
elif marks >= passing_marks and marks < 60:
    print("D Grade")
elif marks > 60 and marks < 70:
    print("C Grade")
elif marks > 70 and marks < 80:
    print("B Grade")
elif marks > 80 and marks < 100:
    print("A+ Grade")
elif marks == 100:
    print("Student Top In Exam 🎓🎖️")
elif marks < 0:
    print("Please Enter the Valid Marks !")
elif marks > 100:
    print("Please Enter the less and equall 100")
elif marks < 40:
    print("Failed ❌")
else:
    print("System has disturb")