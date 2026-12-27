def main():
    try:
        n1 = int(input("Enter the 1st number : "))
        n2 = int(input("Enter the 2nd number : "))
        divide = n1 / n2
        print(divide)
        return  # Exits the function early
    except ZeroDivisionError:
        print("Input can't Divide by zero ⚠️")
    finally:
        # This still runs even with 'return' or an uncaught ValueError!
        print("End")

main()
