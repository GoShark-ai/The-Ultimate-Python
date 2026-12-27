# Match & Case Concept 

grade = str(input("Enter the grade (A,B,C,D,F) : ")).upper()

match grade:
    case "A" :
        print("Student passed with {} grade 🥇 & got 1st position ".format("A"))

    case "B":
        print("Student passed with {} grade 🥈 & got 2nd position ".format("B"))

    case "C":
        print("Student passed with {} grade 🥉 & got 3rd position ".format("C"))

    case "D":
        print("Student passed with {} Grade".format("D"))

    case "F":
        print("Student Fail {}".format("F"))

    # ' _ ' if no one case match
    case _: # Default Case
        print("Invaild grade 💀")