# Matric Registration System (Mini Project for Practicing User-Defined Functions)

def menu():
    print("=" * 40)
    print("   🎓 Matric Registration System 🎓   ")
    print("=" * 40)

menu()

student = []


def add_student():
    print("=" * 40)
    student_data = {
        "name": input("Enter student name: ").strip(),
        "father_name": input("Enter father name: ").strip(),
        "age": int(input("Enter age: ")),
        "class": int(input("Enter class (9/10): ")),
        "gender": input("Enter gender (Male/Female): ").lower(),
        "board": input("Enter board (BISE/PECTAA): ").upper(),
        "admission_type": input("Enter admission type (Regular/Private): ").capitalize(),
        "fee_status": input("Enter fee status (Paid/Unpaid): ").capitalize()
    }

    return student_data

    hello = str("hello")

    """
    The return statement immediately terminates the function and sends a value back to the caller. Therefore, any code after an executed return statement will not run.
    """
    return hello  # Never executes


data = add_student()


# Data Validation

def validate_dictionarydata(data):

    # Checking Student and their father name
    if (list(data.items())[0][1] == "" or list(data.items())[1][1] == ""):
        return False

    # Checking Age
    if (list(data.items())[2][1] < 0):
        return False
    else:
        if not (list(data.items())[2][1] > 13):
            return False

    # Checking class is 9th or 10th
    if not (list(data.items())[3][1] == 9 or list(data.items())[3][1] == 10):
        return False

    # Checking male or female
    if not (list(data.items())[4][1] == "male" or list(data.items())[4][1] == "female"):
        return False

    # Checking the board
    if not (list(data.items())[5][1] in ("BISE", "PECTAA")):
        return False

    # Checking the Admission-type
    if not (list(data.items())[6][1] in ("Regular", "Private")):
        return False

    # Checking fee status
    if not (list(data.items())[7][1] in ("Paid", "Unpaid")):
        return False

    return True


decide_registration = validate_dictionarydata(data)

if decide_registration:
    student.append(data)
    print("Student Successfully Registered ✅")
else:
    print("Student Cannot Be Registered ❌")