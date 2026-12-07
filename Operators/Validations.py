# INPUT VALIDATION

def get_valid_number(message, minimum):
    """
    ASK THE USER TO ENTER A WHOLE NUMBER THAT IS GREATER OR EQUAL
    TO THE SPECIFIED MINIMUM.
    REPEATS UNTIL THE USER ENTERS A VALID NUMBER.

    Return:
           Valid Number whole number >= minimum
    """
    while True:
        number = input(message)  # Convert input to an integer

        if number.isdigit():  # ensure only digits are entered
            number = int(number)

            if number >= minimum:  # check if number meets the minimum
                return number  # return valid number

        print(f"Enter a number that is atleast{minimum}, ")


def get_valid_grade(Subject):
    """
    ASK USER TO ENTER GRADE FOR EACH SUBJECT
    ACCEPTS ONLY WHOLE NUMBER GRADES BETWEEN 0 AND 100

    Return:
        GRADE BETWEEN 0 AND 100
    """
    while True:
        try:
            grade = int(input(f"Enter {Subject} Grade:").strip())

            if 0 <= grade <= 100:  # validate grades to allow grades between 0 and 100
                return grade
            print("Invalid Grade.Grade must be between 0 and 100")

        except ValueError:
            print("Invalid input. Please enter a whole number")


def enter_Subjects():
    """
    ASKS THE USER FOR NUMBER OF SUBJECTS USING THE Get_Valid_number Function.
    ASKS THE USER TO ENTER SUBJECTS FOR THE GRADEBOOK ACCORDING TO THE NUMBER OF SUBJECTS.
    PREVENTS EMPTY SUBJECT NAMES AND DUPLICATE NAMES.

    Return:
           List of valid Subjects
    """
    subjects = []  # list of subjects in the gradebook

    # Get the number of subjects allowing a minimum of 1
    Number_Of_Subjects = get_valid_number("Enter Number of Subjects:", 1)

    # keep asking until the required number of valid subjects is collected
    while len(subjects) < Number_Of_Subjects:
        subject = input("Enter Subject:").strip().title()

        if subject == "" or subject.isdigit():
            print("Subject cannot be empty or numeric")

        elif subject.lower() in [item.lower() for item in subjects]:  # case sensitive duplicate check
            print("Subject Already Exists")

        else:
            subjects.append(subject)
            print("Subject added successfully")
    return subjects


def Student_Names():
    """
    ASK USER FOR STUDENT'S FULL NAME AND SURNAME.
    REJECTS EMPTY NAMES AND RETURNS THE FULL NAMES AS ONE STRING

    Return:
          Full name (First Name + Surname)
    """
    while True:
        First_name = input("Enter First Name:").strip()  # ask for student name
        Surname = input("Enter Surname:").strip()

        # valid name has only letters, hyphens, apostrophes or spaces and contains at least one letter
        valid_first = (
            all(char.isalpha() or char in "-' " for char in First_name)
            and any(char.isalpha() for char in First_name)
        )

        valid_surname = (
            all(char.isalpha() or char in "-' " for char in Surname)
            and any(char.isalpha() for char in Surname)
        )

        if valid_first and valid_surname:
            return f"{First_name.title()} {Surname.title()}"

        print("Invalid Name,First Name and Surname cannot be empty or Numeric")
