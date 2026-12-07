from app.exceptions import DuplicateStudentError, StudentNotFoundError
from app.models.student import Student
from app.cli.validators import Student_Names, get_valid_grade


# STUDENT MANAGEMENT FUNCTIONS

def add_student_interaction(gradebook):
    """Collect student interaction and add student."""
    print("\n-------ADD STUDENT-------")
    name = Student_Names()

    # stop early if student already exists
    if gradebook.search_student(name) is not None:
        print("Student Already Exists")
        return

    grades = {}

    # ask for grade in every subject defined for this gradebook
    for subject in gradebook.subjects:
        grades[subject] = get_valid_grade(subject)

    student = Student(name, grades)

    try:  # catch errors so program does not crash
        gradebook.add_student(student)
    except (DuplicateStudentError, TypeError) as error:
        print("Error:", error)


def update_student_interaction(gradebook):
    """Search for student and update student."""
    name = Student_Names()
    student = gradebook.search_student(name)

    if student is None:
        print("Student does not exist")
        return

    print("Available subjects:", ",".join(gradebook.subjects))

    while True:  # keep asking until user types subject that exists
        subject = input("Enter Subject:").strip()
        actual_subject = None

        for item in gradebook.subjects:
            if item.lower() == subject.lower():
                actual_subject = item
                break

        if actual_subject is None:
            print("Subject not found. Please try again")
        else:
            break

    # get valid grade and replace the old grade for that subject
    grade = get_valid_grade(actual_subject)
    student.add_grade(actual_subject, grade)


def remove_student_interaction(gradebook):
    """Collect student name and remove student record."""
    print("\n------REMOVE STUDENT------")
    name = Student_Names()

    try:  # catch the error instead of program crash
        gradebook.remove_student(name)

    except StudentNotFoundError as error:
        print("Error:", error)


def search_student_interaction(gradebook):
    """Search for student and display student report."""
    name = Student_Names()
    student = gradebook.search_student(name)

    if student is not None:
        print("Student Found")
        student.display_student()
    else:
        print("Student not found")


# MENU

def display_menu():
    """DISPLAY AVAILABLE GRADEBOOK OPERATIONS."""
    print("\n-------GRADEBOOK MENU------")
    print("1. Student  Report")
    print("2. Add New Student")
    print("3. Update Student Grades")
    print("4. Remove Student")
    print("5. Subject-Specific Grades")
    print("6. Search Students")
    print("7. Gradebook Summary Table")
    print("8. Sort Students by Average")
    print("9. Exit")
