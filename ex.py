try:
    user = int(input("Input grade: "))

    if user <= 0 or user > 100:
        print("Error: Please enter a valid numerical score.")
    elif user >= 90:
        print("Grade: A")
    elif user >= 80:
        print("Grade: B")
    elif user >= 70:
        print("Grade: C")
    elif user >= 70:
        print("Grade Needs Improvement")
    else:
        print("Grade Needs Improvement.")
except ValueError:
    print("Invalid Value.")